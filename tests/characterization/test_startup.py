import importlib
from pathlib import Path

import pytest
from django.conf import settings
from django.core.management import call_command
from django.db import connection
from django.urls import resolve

from exam_core.settings_test import validate_test_database_settings


pytestmark = [pytest.mark.characterization, pytest.mark.postgresql]


def test_django_setup_and_system_check():
    call_command("check", verbosity=0)


def test_wsgi_application_imports():
    module = importlib.import_module("exam_core.wsgi")
    assert module.application is not None


def test_asgi_application_imports():
    module = importlib.import_module("exam_core.asgi")
    assert module.application is not None


def test_root_url_resolver_points_to_home():
    match = resolve("/")
    assert match.url_name == "home"


@pytest.mark.django_db
def test_test_connection_is_local_postgresql():
    with connection.cursor() as cursor:
        cursor.execute("SELECT current_database(), version()")
        database_name, version = cursor.fetchone()
    assert connection.vendor == "postgresql"
    assert database_name == "test_diagnosys_phase2"
    assert version.startswith("PostgreSQL 17.")


def test_media_root_is_process_owned_temporary_storage():
    media_root = Path(settings.MEDIA_ROOT).resolve()
    project_media = Path(__file__).resolve().parents[2] / "media"
    assert "diagnosys-phase2-" in str(media_root)
    assert not media_root.is_relative_to(project_media.resolve())
    assert Path(settings.MEDIA_EXAM_USUARIOS_ROOT).resolve().is_relative_to(media_root)


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"ENGINE": "django.db.backends.sqlite3"}, "PostgreSQL"),
        ({"NAME": "diagnosysdb", "TEST": {"NAME": "diagnosysdb"}}, "diagnosysdb"),
        ({"NAME": "ambiguous", "TEST": {"NAME": "ambiguous"}}, "approved"),
        ({"HOST": "db.example.invalid"}, "local"),
        ({"PORT": "5432"}, "5434"),
    ],
)
def test_database_hard_guard_rejects_unsafe_targets(overrides, message):
    database = {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "test_diagnosys_phase2",
        "HOST": "localhost",
        "PORT": "5434",
        "TEST": {"NAME": "test_diagnosys_phase2"},
    }
    database.update(overrides)
    with pytest.raises(RuntimeError, match=message):
        validate_test_database_settings(database)


def test_database_hard_guard_accepts_phase2_target():
    validate_test_database_settings(settings.DATABASES["default"])
