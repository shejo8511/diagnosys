"""Bounded loopback regression for the HTTP parser used before ASGI dispatch."""

import json
import os
from pathlib import Path
import select
import socket
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[2]
SERVER = r'''
import json
from daphne.server import Server
import django
django.setup()
from exam_core.asgi import application

counts = {"normal_dispatches": 0, "protected_dispatches": 0}
async def observed(scope, receive, send):
    if scope["type"] == "http":
        if scope["path"] == "/api/v1/patients/":
            counts["protected_dispatches"] += 1
            # The tripwire never accesses a patient view or the database.
            await send({"type": "http.response.start", "status": 403, "headers": []})
            await send({"type": "http.response.body", "body": b"denied"})
            return
        counts["normal_dispatches"] += 1
    await application(scope, receive, send)

def ready():
    print(json.dumps({"ready": True, "addresses": server.listening_addresses}), flush=True)

server = Server(observed, endpoints=["tcp:port=0:interface=127.0.0.1"],
                ready_callable=ready, verbosity=0, action_logger=None)
try:
    server.run()
finally:
    print(json.dumps({"complete": True, **counts}), flush=True)
'''


def exchange(port, request):
    """Only a dynamically allocated loopback listener; all buffers are capped."""
    with socket.create_connection(("127.0.0.1", port), timeout=3) as connection:
        connection.settimeout(3)
        connection.sendall(request)
        response = bytearray()
        while True:
            try:
                chunk = connection.recv(4096)
            except ConnectionResetError:
                break
            if not chunk:
                break
            response.extend(chunk)
            assert len(response) < 16384, "RESPONSE_LIMIT"
        return bytes(response)


@pytest.mark.parametrize(
    "label,separator", [("bare_lf", b"\n"), ("bare_cr", b"\r"), ("nul", b"\x00")],
    ids=["bare_lf", "bare_cr", "nul"],
)
def test_daphne_rejects_invalid_header_without_dispatch(label, separator):
    process = subprocess.Popen(
        [sys.executable, "-B", "-c", SERVER], cwd=ROOT, env=os.environ.copy(),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    )
    completed_checks = False
    try:
        assert select.select([process.stdout], [], [], 30)[0], "DAPHNE_STARTUP_TIMEOUT"
        ready_line = process.stdout.readline()
        assert ready_line, "DAPHNE_EXITED_BEFORE_READY"
        ready = json.loads(ready_line)
        assert ready["ready"] and len(ready["addresses"]) == 1
        address, port = ready["addresses"][0]
        assert address == "127.0.0.1" and port > 0
        normal = b"GET /health/live/ HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n"
        assert exchange(port, normal).startswith(b"HTTP/1.1 200"), "NORMAL_REQUEST_FAILED"
        # Fixed synthetic input only. Never print request bytes or accept a target URL.
        malformed = (
            b"GET /health/live/ HTTP/1.1\r\nHost: localhost\r\nX-Probe: a"
            + separator + b"Content-Length: 0\r\n\r\n"
            + b"GET /api/v1/patients/ HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n"
        )
        rejected = exchange(port, malformed)
        assert rejected.startswith(b"HTTP/1.1 400"), label + "_NOT_REJECTED"
        assert rejected.count(b"HTTP/1.1 ") == 1, "SECOND_RESPONSE"
        # A rejected connection does not break the next independent connection.
        assert exchange(port, normal).startswith(b"HTTP/1.1 200"), "RECONNECT_FAILED"
        completed_checks = True
    finally:
        process.terminate()
        try:
            output, errors = process.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.communicate(timeout=5)
            pytest.fail("DAPHNE_SHUTDOWN_TIMEOUT", pytrace=False)
        if completed_checks:
            receipts = [json.loads(line) for line in output.splitlines() if line.startswith("{")]
            receipt = next(row for row in receipts if row.get("complete"))
            assert receipt["normal_dispatches"] == 2, "MALFORMED_REQUEST_DISPATCHED"
            assert receipt["protected_dispatches"] == 0, "PROTECTED_ENDPOINT_DISPATCHED"
            assert "DeprecationWarning" not in errors, "DAPHNE_DEPRECATION_WARNING"
