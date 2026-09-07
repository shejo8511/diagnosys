import pytest
import ssl

from scripts.production_smoke import AssetParser, SmokeFailure, target, request
from scripts.render_nginx import render


ENV = {'DIAGNOSYS_SERVER_NAME': 'app.example.invalid',
       'DIAGNOSYS_TLS_CERTIFICATE_PATH': '/etc/tls/fullchain.pem',
       'DIAGNOSYS_TLS_PRIVATE_KEY_PATH': '/etc/tls/private.pem'}


def test_renderer_expands_only_approved_inputs():
    rendered = render(ENV)
    assert '${' not in rendered
    assert '$request_uri' in rendered and '$remote_addr' in rendered
    assert 'client_max_body_size 2621440;' in rendered
    assert 'https://app.example.invalid$request_uri' in rendered


@pytest.mark.parametrize(('name', 'value'), [
    ('DIAGNOSYS_SERVER_NAME', '*'), ('DIAGNOSYS_SERVER_NAME', 'app.invalid; return 200;'),
    ('DIAGNOSYS_TLS_CERTIFICATE_PATH', 'relative.pem'),
    ('DIAGNOSYS_TLS_PRIVATE_KEY_PATH', '/etc/tls/../private.pem'),
    ('DIAGNOSYS_TLS_PRIVATE_KEY_PATH', '/etc/tls/x; include /tmp/evil;'),
    ('DIAGNOSYS_TLS_PRIVATE_KEY_PATH', '/etc/tls/fullchain.pem'),
    ('DIAGNOSYS_MAX_BODY_BYTES', '0'), ('DIAGNOSYS_MAX_BODY_BYTES', '999999999'),
])
def test_renderer_rejects_unsafe_configuration(name, value):
    with pytest.raises(ValueError):
        render({**ENV, name: value})


@pytest.mark.parametrize('url', ['http://app.example.invalid', 'http://192.0.2.1',
    'http://localhost', 'https://user:password@app.example.invalid',
    'https://app.example.invalid/path', 'https://app.example.invalid?token=secret',
    'https://app.example.invalid:invalid', 'file:///tmp/secret'])
def test_smoke_rejects_unsafe_targets_even_with_local_flag(url):
    with pytest.raises(SmokeFailure):
        target(url, allow_local_http=True)


def test_smoke_allows_https_and_explicit_local_fixture_only():
    assert target('https://app.example.invalid')[0] == 'https'
    assert target('http://127.0.0.1:8081', True, 'app.example.invalid')[0] == 'http'
    with pytest.raises(SmokeFailure):
        target('http://127.0.0.1:8081')
    with pytest.raises(SmokeFailure):
        target('https://app.example.invalid', False, 'other.invalid')
    with pytest.raises(SmokeFailure):
        target('https://@app.example.invalid')


@pytest.mark.parametrize('asset', ['https://foreign.invalid/x.js', '//foreign.invalid/x.js',
                                  '/app/assets/../../secret.js', '/assets/index.js'])
def test_smoke_never_fetches_untrusted_asset_locations(asset):
    with pytest.raises(SmokeFailure):
        AssetParser().feed(f'<script src="{asset}"></script>')


def test_smoke_get_verifies_tls_has_timeout_and_never_follows_redirect(monkeypatch):
    calls = []
    class Connection:
        def __init__(self, host, port, timeout, context):
            assert host == 'app.example.invalid'
            assert timeout == 10
            assert context.verify_mode == ssl.CERT_REQUIRED
            assert context.check_hostname is True
        def request(self, method, route, headers):
            calls.append((method, route))
            assert not any(key.lower() in ('authorization', 'cookie') for key in headers)
        def getresponse(self):
            return self
        status = 302
        def getheaders(self):
            return [('Location', 'https://untrusted.example.invalid/secret')]
        def read(self, bound):
            assert bound == 2 * 1024 * 1024 + 1
            return b''
        def close(self):
            pass
    monkeypatch.setattr('scripts.production_smoke.http.client.HTTPSConnection', Connection)
    assert request(target('https://app.example.invalid'), '/app/login')[0] == 302
    assert calls == [('GET', '/app/login')]
