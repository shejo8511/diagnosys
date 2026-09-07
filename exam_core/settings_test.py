"""Isolated settings for the Phase 2 PostgreSQL test harness.

Importing this module fails closed unless the target is an explicitly named,
local PostgreSQL test database. All filesystem roots used by application code
are redirected to a process-owned temporary directory.
"""

import os
import re
import tempfile
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured


def _required_test_env(name):
    value = os.environ.get(name)
    if not value:
        raise ImproperlyConfigured(
            f"Required Phase 2 test environment variable {name} is not configured."
        )
    return value


_TEST_DATABASE_NAME = _required_test_env("TEST_DB_NAME")
_TEST_DATABASE_USER = _required_test_env("TEST_DB_USER")
_TEST_DATABASE_PASSWORD = _required_test_env("TEST_DB_PASSWORD")
_TEST_DATABASE_HOST = _required_test_env("TEST_DB_HOST")
_TEST_DATABASE_PORT = _required_test_env("TEST_DB_PORT")
_TEST_SECRET_KEY = _required_test_env("TEST_DJANGO_SECRET_KEY")

# The base settings intentionally require environment variables. Feed them
# only the isolated test values before importing; no runtime secret is reused.
os.environ["DJANGO_SECRET_KEY"] = _TEST_SECRET_KEY
os.environ["DB_NAME"] = _TEST_DATABASE_NAME
os.environ["DB_USER"] = _TEST_DATABASE_USER
os.environ["DB_PASSWORD"] = _TEST_DATABASE_PASSWORD
os.environ["DB_HOST"] = _TEST_DATABASE_HOST
os.environ["DB_PORT"] = _TEST_DATABASE_PORT

from .settings import *  # noqa: E402,F403


_ALLOWED_TEST_DATABASE = re.compile(r"^(?:diagnosys_test|test_diagnosys(?:_[a-z0-9_]+)?)$")


def validate_test_database_settings(database):
    """Raise before Django opens an unsafe database connection."""
    engine = database.get("ENGINE", "")
    name = str(database.get("NAME", ""))
    test_name = str(database.get("TEST", {}).get("NAME", name))
    host = str(database.get("HOST", ""))
    port = str(database.get("PORT", ""))

    if engine != "django.db.backends.postgresql":
        raise RuntimeError("Phase 2 tests require the PostgreSQL backend.")
    if name == "diagnosysdb" or test_name == "diagnosysdb":
        raise RuntimeError("Phase 2 tests refuse the main diagnosysdb database.")
    if not _ALLOWED_TEST_DATABASE.fullmatch(name):
        raise RuntimeError("Phase 2 database name is not an approved test name.")
    if not _ALLOWED_TEST_DATABASE.fullmatch(test_name):
        raise RuntimeError("Phase 2 Django TEST database name is not approved.")
    if host != "localhost":
        raise RuntimeError("Phase 2 tests only permit the local PostgreSQL host.")
    if port != "5434":
        raise RuntimeError("Phase 2 tests only permit PostgreSQL port 5434.")


DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": _TEST_DATABASE_NAME,
        "USER": _TEST_DATABASE_USER,
        "PASSWORD": _TEST_DATABASE_PASSWORD,
        "HOST": _TEST_DATABASE_HOST,
        "PORT": _TEST_DATABASE_PORT,
        "TEST": {"NAME": _TEST_DATABASE_NAME},
    }
}
validate_test_database_settings(DATABASES["default"])

# Rebase even legacy BASE_DIR + URL concatenations inside a disposable tree.
_TEST_FILESYSTEM = tempfile.TemporaryDirectory(prefix="diagnosys-phase2-")
BASE_DIR = Path(_TEST_FILESYSTEM.name)
MEDIA_ROOT = os.path.join(BASE_DIR, "media")
MEDIA_EXAM_USUARIOS_ROOT = os.path.join(MEDIA_ROOT, "exams", "usuarios") + os.sep
EXAMS_SAMPLE_ROOT = MEDIA_EXAM_USUARIOS_ROOT
PDF_SAVE_ROOT = MEDIA_EXAM_USUARIOS_ROOT
MEDIA_EXAM_PDF = "/media/exams/usuarios/"
STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")

ALLOWED_HOSTS = ["testserver", "localhost"]
SECRET_KEY = _TEST_SECRET_KEY
RATE_LIMIT_HASH_KEY = "phase9-test-rate-limit-hmac-key-xxxxxxxxxxxxxxxx"
DEBUG = False
