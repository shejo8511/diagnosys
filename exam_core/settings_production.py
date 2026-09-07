"""Production-only security policy layered on the shared project settings."""

import os

from django.core.exceptions import ImproperlyConfigured

from .settings import *  # noqa: F403
from . import production_contract as contract
from .safe_logging import production_logging_config


def _required_csv_env(name):
    raw_value = os.environ.get(name, "")
    values = [value.strip() for value in raw_value.split(",") if value.strip()]
    if not values:
        raise ImproperlyConfigured(
            f"Required production environment variable {name} is not configured."
        )
    return values


def _required_env_value(name):
    value = os.environ.get(name, "")
    if not value.strip():
        raise ImproperlyConfigured(
            f"Required production environment variable {name} is not configured."
        )
    return value


def _required_bool_env(name):
    value = _required_env_value(name).casefold()
    if value not in {"true", "false"}:
        raise ImproperlyConfigured(f"{name} must be exactly true or false.")
    return value == "true"


def _positive_int_env(name, default):
    raw_value = os.environ.get(name, str(default))
    try:
        value = int(raw_value)
    except ValueError:
        raise ImproperlyConfigured(f"{name} must be a positive integer.") from None
    if value <= 0:
        raise ImproperlyConfigured(f"{name} must be a positive integer.")
    return value


DEBUG = False
for _flag in ("DEBUG", "DJANGO_DEBUG"):
    if _flag in os.environ and os.environ[_flag].casefold() not in {"false", "0"}:
        raise ImproperlyConfigured(f"{_flag} must be false in production.")
if os.environ.get("DATABASE_URL"):
    raise ImproperlyConfigured("DATABASE_URL is unsupported; configure explicit DB components.")
for _component in ("DB_NAME", "DB_USER", "DB_PASSWORD", "DB_HOST", "DB_PORT"):
    _required_env_value(_component)
if not os.environ["DB_PORT"].isascii() or not os.environ["DB_PORT"].isdigit() or not (
    1 <= int(os.environ["DB_PORT"]) <= 65535
):
    raise ImproperlyConfigured("DB_PORT must be an integer between 1 and 65535.")
DATABASES["default"]["OPTIONS"] = {"connect_timeout": 5}  # noqa: F405

ALLOWED_HOSTS = _required_csv_env("DJANGO_ALLOWED_HOSTS")
CSRF_TRUSTED_ORIGINS = _required_csv_env("DJANGO_CSRF_TRUSTED_ORIGINS")
RATE_LIMIT_HASH_KEY = _required_env_value("RATE_LIMIT_HASH_KEY")
try:
    SECRET_KEY = contract.secret(SECRET_KEY, "DJANGO_SECRET_KEY", 50)  # noqa: F405
    ALLOWED_HOSTS = [contract.hostname(host, "DJANGO_ALLOWED_HOSTS") for host in ALLOWED_HOSTS]
    CSRF_TRUSTED_ORIGINS = [
        contract.https_origin(origin, ALLOWED_HOSTS, "DJANGO_CSRF_TRUSTED_ORIGINS")
        for origin in CSRF_TRUSTED_ORIGINS
    ]
    RATE_LIMIT_HASH_KEY = contract.secret(RATE_LIMIT_HASH_KEY, "RATE_LIMIT_HASH_KEY", 32)
    DATA_UPLOAD_MAX_MEMORY_SIZE = contract.body_bytes(
        os.environ.get("DIAGNOSYS_MAX_BODY_BYTES", str(contract.DEFAULT_BODY_BYTES))
    )
except ValueError as _configuration_error:
    raise ImproperlyConfigured(str(_configuration_error)) from None
if RATE_LIMIT_HASH_KEY == SECRET_KEY:  # noqa: F405
    raise ImproperlyConfigured("RATE_LIMIT_HASH_KEY must be distinct from DJANGO_SECRET_KEY.")

RATE_LIMIT_POLICIES = {
    scope: {
        "limit": _positive_int_env(
            f"RATE_LIMIT_{scope}_LIMIT", policy["limit"]
        ),
        "window_seconds": _positive_int_env(
            f"RATE_LIMIT_{scope}_WINDOW_SECONDS", policy["window_seconds"]
        ),
    }
    for scope, policy in RATE_LIMIT_POLICIES.items()  # noqa: F405
}

TRUST_PROXY_HEADERS = _required_bool_env("TRUST_PROXY_HEADERS")
_private_network = os.environ.get("DIAGNOSYS_PRIVATE_BACKEND_CONFIRMED", "false").casefold()
if _private_network not in {"true", "false"}:
    raise ImproperlyConfigured("DIAGNOSYS_PRIVATE_BACKEND_CONFIRMED must be true or false.")
if TRUST_PROXY_HEADERS and _private_network != "true":
    raise ImproperlyConfigured("TRUST_PROXY_HEADERS requires DIAGNOSYS_PRIVATE_BACKEND_CONFIRMED=true.")
USE_X_FORWARDED_HOST = False
USE_X_FORWARDED_PORT = False

# Both public asset trees are disjoint from private clinical MEDIA_ROOT.
# Legacy reporting still uses BASE_DIR/media; production mounts persistent
# private storage there, never copies media into either public asset tree.
STATIC_URL = "/static/"
STATIC_ROOT = "/srv/diagnosys/static"
STATICFILES_DIRS = [BASE_DIR / "static"]  # noqa: F405
LOGGING = production_logging_config()

SESSION_COOKIE_SECURE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"

CSRF_COOKIE_SECURE = True
CSRF_COOKIE_HTTPONLY = False
CSRF_COOKIE_SAMESITE = "Lax"

SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = False
SECURE_HSTS_PRELOAD = False
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "strict-origin-when-cross-origin"
X_FRAME_OPTIONS = "DENY"

# Enabled only when clients cannot reach Django/Daphne directly and the
# reference proxy overwrites the client-supplied forwarding headers.
SECURE_PROXY_SSL_HEADER = (
    ("HTTP_X_FORWARDED_PROTO", "https") if TRUST_PROXY_HEADERS else None
)

# Enforced by the same-origin reverse proxy only for the React /app/ surface.
# Legacy templates remain outside this strict route-scoped policy.
REACT_CSP_POLICY = (
    "default-src 'self'; "
    "script-src 'self'; "
    "style-src 'self'; "
    "img-src 'self' blob:; "
    "connect-src 'self'; "
    "frame-src blob:; "
    "object-src 'none'; "
    "base-uri 'self'; "
    "form-action 'self'; "
    "frame-ancestors 'none'"
)
