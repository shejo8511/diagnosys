import pytest
import subprocess
import sys
from pathlib import Path

from tests.security_hardening.test_production_settings import _production_env, _run_python


@pytest.mark.parametrize(("name", "value"), [
    ("DEBUG", "true"), ("DJANGO_DEBUG", "1"),
    ("DJANGO_SECRET_KEY", "change-me-" * 12),
    ("DJANGO_SECRET_KEY", "django-insecure-" + "abcd1234" * 10),
    ("DJANGO_SECRET_KEY", "x" * 100),
    ("DJANGO_SECRET_KEY", "short"),
    ("RATE_LIMIT_HASH_KEY", "replace-me-" * 8),
    ("RATE_LIMIT_HASH_KEY", "short"),
    ("DJANGO_ALLOWED_HOSTS", ""),
    ("DJANGO_ALLOWED_HOSTS", ".example.invalid"),
    ("DJANGO_ALLOWED_HOSTS", "https://app.example.invalid"),
    ("DJANGO_ALLOWED_HOSTS", "app.example.invalid:443"),
    ("DJANGO_ALLOWED_HOSTS", "[::1]"),
    ("DJANGO_ALLOWED_HOSTS", "0.0.0.0"),
    ("DJANGO_ALLOWED_HOSTS", "192.0.2.1"),
    ("DJANGO_CSRF_TRUSTED_ORIGINS", "https://other.example.invalid"),
    ("DJANGO_CSRF_TRUSTED_ORIGINS", "https://app.example.invalid/path"),
    ("DJANGO_CSRF_TRUSTED_ORIGINS", "https://name:password@app.example.invalid"),
    ("DJANGO_CSRF_TRUSTED_ORIGINS", "https://app.example.invalid:8443"),
    ("DJANGO_CSRF_TRUSTED_ORIGINS", "https://app.example.invalid?q=1"),
    ("DB_NAME", None), ("DB_USER", None), ("DB_PASSWORD", None),
    ("DB_HOST", None), ("DB_PORT", None), ("DB_PASSWORD", "  "),
    ("DB_PORT", "0"), ("DB_PORT", "65536"), ("DB_PORT", "invalid"),
    ("DATABASE_URL", "postgresql://synthetic:sentinel@db.example.invalid/db"),
    ("TRUST_PROXY_HEADERS", "true"),
    ("DIAGNOSYS_PRIVATE_BACKEND_CONFIRMED", "yes"),
    ("DIAGNOSYS_MAX_BODY_BYTES", "0"),
    ("DIAGNOSYS_MAX_BODY_BYTES", "2621439"),
    ("DIAGNOSYS_MAX_BODY_BYTES", "16777217"),
    ("DIAGNOSYS_MAX_BODY_BYTES", "unlimited"),
    ("RATE_LIMIT_CAPTURE_LIMIT", "0"),
    ("RATE_LIMIT_CAPTURE_WINDOW_SECONDS", "invalid"),
])
def test_production_rejects_unsafe_inputs_without_echoing_values(name, value):
    result = _run_python("from exam_core import settings_production", **{name: value})
    assert result.returncode != 0
    assert name in result.stderr
    if value and len(value) > 12:
        assert value not in result.stderr


def test_production_asset_body_and_proxy_defaults():
    result = _run_python("""
from exam_core import settings_production as s
assert s.DATA_UPLOAD_MAX_MEMORY_SIZE == 2621440
assert s.STATIC_URL == '/static/'
assert s.STATIC_ROOT == '/srv/diagnosys/static'
assert s.STATICFILES_DIRS == [s.BASE_DIR / 'static']
assert str(s.MEDIA_ROOT) == str(s.BASE_DIR / 'media')
assert s.USE_X_FORWARDED_HOST is False
assert s.USE_X_FORWARDED_PORT is False
assert s.DATABASES['default']['OPTIONS']['connect_timeout'] == 5
""")
    assert result.returncode == 0, result.stderr


def test_production_accepts_explicit_upper_body_bound_and_exact_origin():
    result = _run_python("""
from exam_core import settings_production as s
assert s.DATA_UPLOAD_MAX_MEMORY_SIZE == 16777216
""", DIAGNOSYS_MAX_BODY_BYTES="16777216",
        DJANGO_CSRF_TRUSTED_ORIGINS="https://app.example.invalid:443")
    assert result.returncode == 0, result.stderr


def test_production_launcher_rejects_nonproduction_module():
    root = Path(__file__).resolve().parents[2]
    result = subprocess.run(['bash', 'scripts/run_production.sh', 'check'], cwd=root,
                            env=_production_env(DJANGO_SETTINGS_MODULE='exam_core.settings_test'),
                            capture_output=True, text=True)
    assert result.returncode == 2
    assert 'requires exam_core.settings_production' in result.stderr


@pytest.mark.parametrize('module', ['wsgi', 'asgi'])
def test_wsgi_and_asgi_load_independently_with_production_environment(module):
    result = _run_python(f"""
import exam_core.{module}
from django.conf import settings
assert settings.SETTINGS_MODULE == 'exam_core.settings_production'
assert settings.DEBUG is False
""")
    assert result.returncode == 0, result.stderr


def test_gunicorn_private_launcher_config_is_loadable():
    root = Path(__file__).resolve().parents[2]
    result = subprocess.run([sys.executable, '-m', 'gunicorn', '--check-config',
                             '-c', 'deploy/gunicorn.conf.py', 'exam_core.wsgi:application'],
                            cwd=root, env=_production_env(GUNICORN_CMD_ARGS=None),
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    source = (root / 'deploy/gunicorn.conf.py').read_text()
    assert 'bind = "127.0.0.1:8000"' in source
    assert 'accesslog = None' in source
    launcher = (root / 'scripts/run_production.sh').read_text()
    assert 'unset GUNICORN_CMD_ARGS' in launcher
    assert '-b 127.0.0.1 -p 8001 --access-log /dev/null --verbosity 0' in launcher


def test_collectstatic_keeps_legacy_and_admin_assets_outside_media(tmp_path, settings):
    from django.core.management import call_command
    root = Path(__file__).resolve().parents[2]
    settings.STATICFILES_DIRS = [root / 'static']
    settings.STATIC_ROOT = str(tmp_path / 'collected')
    call_command('collectstatic', interactive=False, verbosity=0)
    assert (Path(settings.STATIC_ROOT) / 'admin/css/base.css').is_file()
    # Django intentionally ignores hidden OS metadata, not deployable assets.
    source_files = [path for path in (root / 'static').rglob('*')
                    if path.is_file() and not any(part.startswith('.')
                    for part in path.relative_to(root / 'static').parts)]
    assert source_files
    assert all((Path(settings.STATIC_ROOT) / path.relative_to(root / 'static')).is_file()
               for path in source_files)
    assert not Path(settings.STATIC_ROOT).is_relative_to(Path(settings.MEDIA_ROOT))
    assert not (Path(settings.STATIC_ROOT) / '.DS_Store').exists()
