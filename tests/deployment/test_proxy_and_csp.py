from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[2]
NGINX = (ROOT / "deploy/nginx/diagnosys.conf.template").read_text()
VITE = (ROOT / "frontend/vite.config.ts").read_text()


def _location_body(path_pattern):
    match = re.search(
        rf"location\s+[^{{]*{re.escape(path_pattern)}[^{{]*\{{(?P<body>.*?)\n\s*\}}",
        NGINX,
        re.DOTALL,
    )
    assert match is not None
    return match.group("body")


def test_reference_proxy_has_https_same_origin_routes_and_spa_fallback():
    assert "return 301 https://${DIAGNOSYS_SERVER_NAME}$request_uri;" in NGINX
    assert "location ^~ /app/" in NGINX
    assert "try_files $uri $uri/ /app/index.html;" in NGINX
    assert "location ^~ /api/" in NGINX
    assert "proxy_pass http://diagnosys_http;" in NGINX
    assert "location /" in NGINX
    assert 'const DEFAULT_APP_BASE = "/app/";' in VITE


def test_websocket_proxy_preserves_upgrade_and_overwrites_forwarding_headers():
    websocket = _location_body("/ws/")
    assert "proxy_pass http://diagnosys_asgi;" in websocket
    assert "proxy_set_header Upgrade $http_upgrade;" in websocket
    assert "proxy_set_header Connection $diagnosys_connection_upgrade;" in websocket
    assert "proxy_set_header Host $host;" in websocket
    assert "proxy_set_header X-Forwarded-Proto https;" in websocket
    assert "proxy_set_header X-Forwarded-For $remote_addr;" in websocket
    assert "proxy_add_x_forwarded_for" not in websocket


def test_clinical_media_is_explicitly_denied_not_served_or_proxied():
    media = _location_body("/media/")
    assert "return 404;" in media
    assert "alias " not in media
    assert "root " not in media
    assert "proxy_pass" not in media


def test_react_csp_is_enforced_without_unsafe_script_or_data_sources():
    app = _location_body("/app/")
    policy = re.search(r'Content-Security-Policy "([^"]+)"', app).group(1)
    assert "default-src 'self'" in policy
    assert "script-src 'self'" in policy
    assert "style-src 'self'" in policy
    assert "img-src 'self' blob:" in policy
    assert "connect-src 'self'" in policy
    assert "frame-src blob:" in policy
    assert "object-src 'none'" in policy
    assert "frame-ancestors 'none'" in policy
    assert "unsafe-inline" not in policy
    assert "unsafe-eval" not in policy
    assert "data:" not in policy


def test_proxy_header_ownership_and_capture_body_bound_are_explicit():
    assert 'server_tokens off;' in NGINX
    assert 'add_header Strict-Transport-Security "max-age=31536000" always;' in NGINX
    assert "proxy_hide_header Strict-Transport-Security;" in NGINX
    assert 'add_header X-Content-Type-Options "nosniff" always;' in NGINX
    assert 'add_header Referrer-Policy "strict-origin-when-cross-origin" always;' in NGINX
    assert 'add_header X-Frame-Options "DENY" always;' in NGINX
    assert "client_max_body_size ${DIAGNOSYS_MAX_BODY_BYTES};" in NGINX
    assert "ssl_certificate     ${DIAGNOSYS_TLS_CERTIFICATE_PATH};" in NGINX
    assert "ssl_certificate_key ${DIAGNOSYS_TLS_PRIVATE_KEY_PATH};" in NGINX
