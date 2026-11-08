"""Mail remains outside the application boundary with the fixed stable release."""

import ast
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import select
import socket
import struct
import subprocess
import sys

from django.conf import settings
import pytest


ROOT = Path(__file__).resolve().parents[2]
POLICY = ROOT / "security/advisory_exceptions.json"
SKIP = {".git", "node_modules", "dist", "media", "__pycache__"}


def project_files(root):
    for directory, directories, files in os.walk(root):
        directories[:] = [d for d in directories if d not in SKIP and not d.startswith(".venv")]
        for name in files:
            path = Path(directory) / name
            if not path.is_symlink():
                yield path


def forbidden_imports(source):
    result = []
    for node in ast.walk(ast.parse(source)):
        names = []
        if isinstance(node, ast.Import):
            names = [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names = [node.module or ""] + [f"{node.module}.{a.name}" for a in node.names]
        elif isinstance(node, ast.Call):
            function = ast.unparse(node.func)
            if function.endswith(("import_module", "__import__")) and node.args:
                if isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
                    names = [node.args[0].value]
        if any(n == "twisted.mail" or n.startswith("twisted.mail.") or n == "imaplib" for n in names):
            result.append(node.lineno)
        if isinstance(node, ast.ClassDef) and any(
            re.search(r"\b(?:IMAP4Server|IMAP4Client|MemoryAccount(?:WithoutNamespaces)?)\b", ast.unparse(b))
            for b in node.bases
        ):
            result.append(node.lineno)
    return result


def forbidden_network_config(text):
    # Fail closed on mail protocols, Nginx mail blocks and either IMAP port.
    text = "\n".join(line.split("#", 1)[0] for line in text.splitlines())
    return bool(re.search(r"(?i)\b(?:imaps?|pop3s?|smtp)\b|\bmail\s*\{|(?<![\w.])(?:143|993)(?![\w.])", text))


def test_project_has_no_twisted_mail_imports():
    failures = []
    for path in project_files(ROOT):
        if path.suffix == ".py":
            failures.extend((str(path.relative_to(ROOT)), line) for line in forbidden_imports(path.read_text()))
    assert failures == []


def test_no_new_mail_feature_or_listener_configuration_in_project_text():
    # The only excluded executable text is the exact security-control files
    # containing negative fixtures and this advisory's identity. Their imports
    # are still AST checked, and the runtime test runs in a separate process.
    controls = {
        "scripts/dependency_security_gate.py",
        "tests/security_hardening/test_dependency_security_gate.py",
        "tests/security_hardening/test_twisted_imap_reachability.py",
        # Bounded protocol regression runs only in an isolated subprocess.
        "tests/security_hardening/test_twisted_security_fixes.py",
    }
    failures = []
    for path in project_files(ROOT):
        relative = path.relative_to(ROOT).as_posix()
        if relative in controls or relative.startswith(("docs/", "security/", "requirements/")):
            continue
        if path.suffix.lower() not in {".py", ".sh", ".html", ".js", ".ts", ".tsx", ".json", ".yaml", ".yml", ".conf", ".template", ".example"}:
            continue
        if relative == "frontend/package-lock.json":
            continue
        text = path.read_text()
        if re.search(r"(?i)twisted[./]mail|\bimap(?:4|s|4server|4client)?\b|\bMemoryAccount\b|wildcardToRegexp|\blsub\b", text):
            failures.append(relative)
        if re.search(r"(?im)\b(?:port|listen|bind|endpoint)[\w]*[^\n]{0,80}\b(?:143|993)\b", text):
            failures.append(relative)
    assert failures == []


def test_reference_deployment_has_no_mail_protocol_or_imap_ports():
    paths = list(project_files(ROOT / "deploy"))
    paths += list(project_files(ROOT / "scripts"))
    # Python test/security scanners contain intentionally forbidden sample strings;
    # imports are AST-checked separately. Operational launch/render commands are
    # checked in full, as are all reference proxy/process configuration files.
    paths = [p for p in paths if p != ROOT / "scripts/dependency_security_gate.py"]
    assert paths
    assert [str(p.relative_to(ROOT)) for p in paths if forbidden_network_config(p.read_text())] == []
    launcher = (ROOT / "scripts/run_production.sh").read_text()
    assert "-b 127.0.0.1 -p 8001" in launcher
    assert 'bind = "127.0.0.1:8000"' in (ROOT / "deploy/gunicorn.conf.py").read_text()


@pytest.mark.parametrize("source", [
    "import twisted.mail.imap4", "from twisted import mail",
    "from twisted.mail import imap4", "import importlib; importlib.import_module('twisted.mail.imap4')",
    "import imaplib", "class Feature(IMAP4Server): pass",
])
def test_import_guard_rejects_mail_features(source):
    assert forbidden_imports(source)


@pytest.mark.parametrize("config", [
    "listen 143;", "listen [::]:993 ssl;", "mail { server {} }",
    "protocol imap;", "proxy_pass imaps://localhost;", "--port 993",
])
def test_network_guard_rejects_mail_exposure(config):
    assert forbidden_network_config(config)


def test_fixed_stable_does_not_retain_an_advisory_exception():
    policy = json.loads(POLICY.read_text())
    assert policy == {"schema_version": 1, "exceptions": []}
    stable = json.loads((ROOT / "security/twisted_stable_policy.json").read_text())
    assert stable["allowed_version"] == "26.10.0"
    assert stable["release_kind"] == "STABLE"
    assert not {"review_date", "hard_review_deadline", "production_allowed"} & stable.keys()
    assert not (ROOT / "security/twisted_rc_policy.json").exists()


SERVER = r'''
import json, sys
seen = set()
def observe(event, args):
    if event == "import" and args and isinstance(args[0], str):
        if args[0] == "twisted.mail" or args[0].startswith("twisted.mail."):
            seen.add(args[0])
sys.addaudithook(observe)
from daphne.server import Server
import django
django.setup()
from exam_core.wsgi import application as wsgi_application
from exam_core.asgi import application
def ready():
    print(json.dumps({"ready": True, "addresses": server.listening_addresses,
                      "frame_limit": server.ws_factory.maxFramePayloadSize,
                      "message_limit": server.ws_factory.maxMessagePayloadSize}), flush=True)
server = Server(application, endpoints=["tcp:port=0:interface=127.0.0.1"],
                ready_callable=ready, verbosity=0)
try:
    server.run()
finally:
    loaded = sorted(n for n in sys.modules if n == "twisted.mail" or n.startswith("twisted.mail."))
    print(json.dumps({"trace_complete": True, "mail_loaded": loaded,
                      "mail_import_events": sorted(seen)}), flush=True)
'''


def receive_exact(connection, size):
    data = b""
    while len(data) < size:
        chunk = connection.recv(size - len(data))
        assert chunk, "WebSocket closed before the complete response"
        data += chunk
    return data


def handshake(port, path, cookie="", origin="http://localhost"):
    connection = socket.create_connection(("127.0.0.1", port), timeout=10)
    key = base64.b64encode(os.urandom(16)).decode("ascii")
    request = (
        f"GET {path} HTTP/1.1\r\nHost: localhost\r\nUpgrade: websocket\r\n"
        f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\n"
        f"Sec-WebSocket-Version: 13\r\nOrigin: {origin}\r\n"
        + (f"Cookie: {cookie}\r\n" if cookie else "") + "\r\n"
    )
    connection.sendall(request.encode("ascii"))
    header = b""
    while not header.endswith(b"\r\n\r\n"):
        header += receive_exact(connection, 1)
        assert len(header) < 16384
    code = int(header.split(b" ", 2)[1])
    if code == 101:
        expected = base64.b64encode(hashlib.sha1((key + "258EAFA5-E914-47DA-95CA-C5AB0DC85B11").encode()).digest())
        assert expected.lower() in header.lower()
    return connection, code


def masked_large_frame(payload, first_byte, declared_length=None):
    length = len(payload) if declared_length is None else declared_length
    mask = os.urandom(4)
    return bytes([first_byte, 0xff]) + struct.pack("!Q", length) + mask + bytes(
        value ^ mask[i % 4] for i, value in enumerate(payload)
    )


def assert_size_violation_drops_connection(connection):
    # Autobahn's production default is failByDrop: a size violation aborts TCP.
    try:
        assert connection.recv(1) == b""
    except ConnectionResetError:
        pass


@pytest.mark.django_db(transaction=True)
@pytest.mark.websocket
def test_daphne_real_websocket_activity_never_loads_imap(client, domain_data):
    assert not any(n == "twisted.mail" or n.startswith("twisted.mail.") for n in sys.modules)
    cookies = {}
    for name in ("user_a", "user_b"):
        client.force_login(domain_data[name])
        cookies[name] = f"{settings.SESSION_COOKIE_NAME}={client.cookies[settings.SESSION_COOKIE_NAME].value}"
        client.cookies.clear()
    environment = dict(os.environ, TEST_DB_NAME=settings.DATABASES["default"]["NAME"])
    process = subprocess.Popen([sys.executable, "-B", "-c", SERVER], cwd=ROOT,
                               env=environment, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, text=True)
    try:
        assert select.select([process.stdout], [], [], 30)[0], "Daphne startup timed out"
        ready = json.loads(process.stdout.readline())
        assert ready["ready"] is True and len(ready["addresses"]) == 1
        assert ready["frame_limit"] == ready["message_limit"] == 1024 * 1024
        address, port = ready["addresses"][0]
        assert address == "127.0.0.1" and port not in (143, 993)
        path = f"/ws/exam/stream/videoStream/{domain_data['user_a'].username}/"
        for cookie, origin in [("", "http://localhost"), (cookies["user_b"], "http://localhost"),
                               (cookies["user_a"], "https://untrusted.phase2.invalid")]:
            connection, status = handshake(port, path, cookie, origin)
            connection.close()
            assert status == 403
        connection, status = handshake(port, path, cookies["user_a"])
        try:
            assert status == 101
            payload = b"synthetic-imap-boundary-frame"
            mask = os.urandom(4)
            connection.sendall(bytes([0x81, 0x80 | len(payload)]) + mask + bytes(
                value ^ mask[i % 4] for i, value in enumerate(payload)
            ))
            first, second = receive_exact(connection, 2)
            assert first == 0x81 and not second & 0x80
            length = second & 0x7f
            if length == 126:
                length = struct.unpack("!H", receive_exact(connection, 2))[0]
            assert length < 4096
            assert json.loads(receive_exact(connection, length)) == {"message": payload.decode()}
        finally:
            connection.close()
        # Reject an oversized announced frame before reading its body.
        connection, status = handshake(port, path, cookies["user_a"])
        try:
            assert status == 101
            connection.sendall(masked_large_frame(b"", 0x81, 1024 * 1024 + 1))
            assert_size_violation_drops_connection(connection)
        finally:
            connection.close()
        # Each frame is below the limit, but the fragmented message exceeds it.
        connection, status = handshake(port, path, cookies["user_a"])
        try:
            assert status == 101
            connection.sendall(masked_large_frame(b"a" * (512 * 1024), 0x01))
            connection.sendall(masked_large_frame(b"", 0x80, 512 * 1024 + 1))
            assert_size_violation_drops_connection(connection)
        finally:
            connection.close()
    finally:
        process.terminate()
        try:
            output, errors = process.communicate(timeout=20)
        except subprocess.TimeoutExpired:
            process.kill()
            process.communicate()
            pytest.fail("Daphne did not shut down cleanly")
    assert process.returncode == 0
    assert "DeprecationWarning" not in errors
    trace = json.loads(output.strip())
    assert trace == {"trace_complete": True, "mail_loaded": [], "mail_import_events": []}
    assert not any(n == "twisted.mail" or n.startswith("twisted.mail.") for n in sys.modules)
