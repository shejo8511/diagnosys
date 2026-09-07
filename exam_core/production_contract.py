"""Value-only deployment validation; errors never echo supplied values."""

import ipaddress
from pathlib import PurePosixPath
import re
from urllib.parse import urlsplit


DEFAULT_BODY_BYTES = 2_621_440
MAX_BODY_BYTES = 16_777_216
HOST_LABEL = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\Z")


def hostname(value, name):
    host = value.lower()
    if "*" in host or host.startswith("."):
        raise ValueError(f"{name} must not contain wildcards.")
    if host == "localhost" or host.endswith(".localhost"):
        raise ValueError(f"{name} must not contain localhost.")
    try:
        address = ipaddress.ip_address(host.strip("[]"))
    except ValueError:
        address = None
    if address is not None:
        if address.is_loopback or address.is_unspecified:
            raise ValueError(f"{name} must not contain localhost.")
        raise ValueError(f"{name} must be an exact DNS hostname.")
    if len(host) > 253 or "." not in host or any(
        not HOST_LABEL.fullmatch(label) for label in host.split(".")
    ):
        raise ValueError(f"{name} must be an exact DNS hostname.")
    return host


def https_origin(value, hosts, name):
    if "*" in value:
        raise ValueError(f"{name} must not contain wildcards.")
    if not value.startswith("https://"):
        raise ValueError(f"{name} must contain HTTPS origins only.")
    try:
        parsed = urlsplit(value)
        port = parsed.port
    except ValueError:
        raise ValueError(f"{name} contains an invalid HTTPS origin.") from None
    host = hostname(parsed.hostname or "", name)
    if (
        parsed.username is not None or parsed.password is not None
        or parsed.path or parsed.query or parsed.fragment
        or host not in hosts or port not in (None, 443)
        or value != f"https://{host}" + (":443" if port == 443 else "")
    ):
        raise ValueError(f"{name} must match an allowed exact HTTPS origin on port 443.")
    return value


def secret(value, name, minimum_bytes):
    normalized = re.sub(r"[^a-z0-9]", "", value.casefold())
    placeholders = ("changeme", "replace", "yoursecret", "yourkey", "placeholder", "example")
    if (
        len(value.encode("utf-8")) < minimum_bytes or len(set(value)) < 5
        or value != value.strip() or "\n" in value or "\r" in value
        or value.startswith("django-insecure-") or "<" in value or ">" in value
        or any(normalized.startswith(marker) for marker in placeholders)
    ):
        raise ValueError(f"{name} must be a non-placeholder secret of at least {minimum_bytes} bytes.")
    return value


def body_bytes(value):
    try:
        result = int(value)
    except (ValueError, TypeError):
        raise ValueError("DIAGNOSYS_MAX_BODY_BYTES must be an integer.") from None
    if not DEFAULT_BODY_BYTES <= result <= MAX_BODY_BYTES:
        raise ValueError("DIAGNOSYS_MAX_BODY_BYTES must be between 2621440 and 16777216.")
    return result


def nginx_path(value, name):
    path = PurePosixPath(value)
    if (
        not value.startswith("/") or str(path) != value or value == "/"
        or ".." in path.parts or not re.fullmatch(r"/[A-Za-z0-9_./-]+", value)
    ):
        raise ValueError(f"{name} must be an absolute injection-safe file path.")
    return value
