import os
from pathlib import Path
import subprocess
import sys

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[2]
PRODUCTION_SECRET = "phase3d-synthetic-production-secret-" + ("x" * 48)


def _production_env(**overrides):
    environment = os.environ.copy()
    environment.update(
        {
            "DJANGO_SETTINGS_MODULE": "exam_core.settings_production",
            "DEBUG": "false",
            "DJANGO_DEBUG": "false",
            "DATABASE_URL": "",
            "DIAGNOSYS_PRIVATE_BACKEND_CONFIRMED": "false",
            "DIAGNOSYS_MAX_BODY_BYTES": "2621440",
            "DJANGO_SECRET_KEY": PRODUCTION_SECRET,
            "DB_NAME": "phase3d_synthetic_production_config",
            "DB_USER": "phase3d_synthetic_user",
            "DB_PASSWORD": "phase3d-synthetic-db-password",
            "DB_HOST": "db.example.invalid",
            "DB_PORT": "5432",
            "DJANGO_ALLOWED_HOSTS": "app.example.invalid",
            "DJANGO_CSRF_TRUSTED_ORIGINS": "https://app.example.invalid",
            "RATE_LIMIT_HASH_KEY": "phase9-production-rate-key-" + ("r" * 48),
            "TRUST_PROXY_HEADERS": "false",
        }
    )
    for name, value in overrides.items():
        if value is None:
            environment.pop(name, None)
        else:
            environment[name] = value
    return environment


def _run_python(source, **environment_overrides):
    return subprocess.run(
        [sys.executable, "-c", source],
        cwd=PROJECT_ROOT,
        env=_production_env(**environment_overrides),
        capture_output=True,
        text=True,
        check=False,
    )


def test_production_security_settings_are_explicit_and_secure():
    result = _run_python(
        """
from exam_core import settings_production as settings
assert settings.DEBUG is False
assert settings.SECRET_KEY
assert settings.DATABASES['default']['ENGINE'] == 'django.db.backends.postgresql'
assert settings.ALLOWED_HOSTS == ['app.example.invalid']
assert settings.CSRF_TRUSTED_ORIGINS == ['https://app.example.invalid']
assert settings.SESSION_COOKIE_SECURE is True
assert settings.SESSION_COOKIE_HTTPONLY is True
assert settings.SESSION_COOKIE_SAMESITE == 'Lax'
assert settings.CSRF_COOKIE_SECURE is True
assert settings.CSRF_COOKIE_HTTPONLY is False
assert settings.CSRF_COOKIE_SAMESITE == 'Lax'
assert settings.SECURE_SSL_REDIRECT is True
assert settings.SECURE_HSTS_SECONDS >= 31536000
assert settings.SECURE_HSTS_INCLUDE_SUBDOMAINS is False
assert settings.SECURE_HSTS_PRELOAD is False
assert settings.SECURE_CONTENT_TYPE_NOSNIFF is True
assert settings.SECURE_REFERRER_POLICY == 'strict-origin-when-cross-origin'
assert settings.X_FRAME_OPTIONS == 'DENY'
assert settings.SECURE_PROXY_SSL_HEADER is None
assert settings.TRUST_PROXY_HEADERS is False
assert settings.RATE_LIMIT_HASH_KEY != settings.SECRET_KEY
assert settings.REACT_CSP_POLICY.startswith("default-src 'self';")
"""
    )
    assert result.returncode == 0, result.stderr


def test_production_secret_is_required_without_fallback():
    result = _run_python(
        "from exam_core import settings_production",
        DJANGO_SECRET_KEY=None,
    )
    assert result.returncode != 0
    assert "DJANGO_SECRET_KEY" in result.stderr
    assert PRODUCTION_SECRET not in result.stderr


@pytest.mark.parametrize(
    "variable",
    ["DJANGO_ALLOWED_HOSTS", "DJANGO_CSRF_TRUSTED_ORIGINS"],
)
def test_production_host_and_origin_configuration_is_required(variable):
    result = _run_python(
        "from exam_core import settings_production",
        **{variable: None},
    )
    assert result.returncode != 0
    assert variable in result.stderr


@pytest.mark.parametrize(
    ("variable", "value"),
    [
        ("DJANGO_ALLOWED_HOSTS", "*"),
        ("DJANGO_CSRF_TRUSTED_ORIGINS", "https://*.example.invalid"),
    ],
)
def test_production_rejects_host_and_origin_wildcards(variable, value):
    result = _run_python(
        "from exam_core import settings_production",
        **{variable: value},
    )
    assert result.returncode != 0
    assert "wildcards" in result.stderr


def test_production_rejects_non_https_trusted_origin():
    result = _run_python(
        "from exam_core import settings_production",
        DJANGO_CSRF_TRUSTED_ORIGINS="http://app.example.invalid",
    )
    assert result.returncode != 0
    assert "HTTPS origins only" in result.stderr


@pytest.mark.parametrize(
    ("variable", "value"),
    [
        ("DJANGO_ALLOWED_HOSTS", "localhost"),
        ("DJANGO_ALLOWED_HOSTS", "127.0.0.1"),
        ("DJANGO_CSRF_TRUSTED_ORIGINS", "https://localhost"),
    ],
)
def test_production_rejects_localhost_hosts_and_origins(variable, value):
    result = _run_python(
        "from exam_core import settings_production",
        **{variable: value},
    )
    assert result.returncode != 0
    assert "localhost" in result.stderr


@pytest.mark.parametrize("variable", ["RATE_LIMIT_HASH_KEY", "TRUST_PROXY_HEADERS"])
def test_production_requires_security_control_inputs(variable):
    result = _run_python(
        "from exam_core import settings_production",
        **{variable: None},
    )
    assert result.returncode != 0
    assert variable in result.stderr


def test_production_proxy_trust_is_explicitly_gated():
    result = _run_python(
        """
from exam_core import settings_production as settings
assert settings.TRUST_PROXY_HEADERS is True
assert settings.SECURE_PROXY_SSL_HEADER == ('HTTP_X_FORWARDED_PROTO', 'https')
""",
        TRUST_PROXY_HEADERS="true",
        DIAGNOSYS_PRIVATE_BACKEND_CONFIRMED="true",
    )
    assert result.returncode == 0, result.stderr


def test_production_rejects_invalid_proxy_flag_and_rate_secret_reuse():
    invalid_flag = _run_python(
        "from exam_core import settings_production",
        TRUST_PROXY_HEADERS="yes",
    )
    assert invalid_flag.returncode != 0
    assert "true or false" in invalid_flag.stderr

    reused_key = _run_python(
        "from exam_core import settings_production",
        RATE_LIMIT_HASH_KEY=PRODUCTION_SECRET,
    )
    assert reused_key.returncode != 0
    assert "distinct" in reused_key.stderr


def test_production_media_url_resolves_only_to_authorized_view():
    result = _run_python(
        """
import django
django.setup()
from django.urls import resolve
from exam.media_views import protected_media
match = resolve('/media/phase3d-synthetic-clinical-file.jpg')
assert match.func is protected_media
"""
    )
    assert result.returncode == 0, result.stderr


def test_django_deploy_check_has_only_intentionally_deferred_hsts_warnings():
    result = subprocess.run(
        [sys.executable, "manage.py", "check", "--deploy"],
        cwd=PROJECT_ROOT,
        env=_production_env(),
        capture_output=True,
        text=True,
        check=False,
    )
    output = result.stdout + result.stderr
    assert result.returncode == 0, output
    assert "security.W005" in output
    assert "security.W021" in output
    assert output.count("?: (security.W") == 2
    assert "System check identified 2 issues" in output
