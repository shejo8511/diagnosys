#!/usr/bin/env python3
"""Local Nginx routing gate, synthetic upstreams, NO certificates or real services.

Only the two listeners and certificate-file directives are adapted to HTTP.
This validates routing/header/body/logging behavior, NOT the real TLS handshake.
The pinned image must already be available locally; this script never pulls it.
"""

import http.client
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time

from production_smoke import SmokeFailure, require, run_checks
from render_nginx import ROOT, render


NGINX_IMAGE_REFERENCE = 'docker.io/library/nginx@sha256:dc5069ad14f19660b141b21236140b91656bf89bbc3e2417c70ae650cd66104c'
HOST = 'app.example.invalid'
REQUEST_ID = '11111111-2222-4333-8444-555555555555'
LIMIT = 2621440
SENTINEL = 'PHASE11_SYNTHETIC_PRIVATE_SENTINEL'


def docker(*arguments):
    result = subprocess.run(['docker', *arguments], capture_output=True, text=True, timeout=45)
    if result.returncode:
        raise SmokeFailure('LOCAL_DOCKER_OR_NGINX_COMMAND_FAILED')
    return result.stdout.strip()


def verify_nginx_image():
    try:
        images = json.loads(docker('image', 'inspect', NGINX_IMAGE_REFERENCE))
    except ValueError:
        raise SmokeFailure('LOCAL_NGINX_IMAGE_METADATA_INVALID') from None
    require(isinstance(images, list) and len(images) == 1
            and isinstance(images[0], dict), 'LOCAL_NGINX_IMAGE_METADATA_INVALID')
    metadata = images[0]
    digests = metadata.get('RepoDigests')
    require(isinstance(digests, list) and all(isinstance(value, str) for value in digests),
            'LOCAL_NGINX_REPODIGEST_MISSING')
    # Docker may display the same Docker Hub RepoDigest in familiar form.
    # Only metadata is normalized; every executable command stays canonical.
    familiar = NGINX_IMAGE_REFERENCE.removeprefix('docker.io/library/')
    canonical_digests = [NGINX_IMAGE_REFERENCE if value == familiar else value for value in digests]
    require(NGINX_IMAGE_REFERENCE in canonical_digests, 'LOCAL_NGINX_REPODIGEST_MISMATCH')
    image_id = metadata.get('Id')
    require(isinstance(image_id, str) and bool(re.fullmatch(r'sha256:[a-f0-9]{64}', image_id)),
            'LOCAL_NGINX_IMAGE_ID_INVALID')
    require(metadata.get('Os') == 'linux' and metadata.get('Architecture') == 'amd64',
            'LOCAL_NGINX_IMAGE_PLATFORM_MISMATCH')
    print('LOCAL_NGINX_IMAGE_IDENTITY=PASS (linux/amd64; approved RepoDigest verified)')


def exchange(port, route, method='GET', body=None, extra=None):
    connection = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
    try:
        connection.request(method, route, body=body, headers={'Host': HOST, **(extra or {})})
        response = connection.getresponse()
        payload = response.read(2 * 1024 * 1024)
        return response.status, dict((k.lower(), v) for k, v in response.getheaders()), payload
    finally:
        connection.close()


def configuration():
    config = render({'DIAGNOSYS_SERVER_NAME': HOST,
                     'DIAGNOSYS_TLS_CERTIFICATE_PATH': '/not-mounted/fullchain.pem',
                     'DIAGNOSYS_TLS_PRIVATE_KEY_PATH': '/not-mounted/private.pem'})
    for old, new in [('listen 80;', 'listen 8080;'), ('listen [::]:80;', 'listen [::]:8080;'),
                     ('listen 443 ssl;', 'listen 8081;'), ('listen [::]:443 ssl;', 'listen [::]:8081;')]:
        require(config.count(old) == 1, 'LISTENER_ADAPTATION')
        config = config.replace(old, new)
    config, removed = re.subn(r'^\s*ssl_certificate(?:_key)?\s+[^;]+;\n', '', config, flags=re.M)
    require(removed == 2, 'CERTIFICATE_DIRECTIVE_ADAPTATION')
    stub = '''
server {
    listen 127.0.0.1:8000;
    client_max_body_size 64m;
    access_log off;
    add_header X-Request-ID "REQUEST_UUID" always;
    location = /api/v1/users/current/ {
        default_type application/json;
        return 403 '{"error":{"code":"authentication_required"}}';
    }
    location = /health/live/ {
        default_type application/json;
        return 200 '{"status":"ok"}';
    }
    location = /api/phase11-headers {
        default_type application/json;
        return 200 '{"host":"$http_host","scheme":"$http_x_forwarded_proto","client":"$http_x_forwarded_for","id":"$http_x_request_id","forwarded":"$http_forwarded","forwarded_host":"$http_x_forwarded_host","forwarded_port":"$http_x_forwarded_port"}';
    }
    location / { return 200 'synthetic upstream'; }
}
server {
    listen 127.0.0.1:8001;
    access_log off;
    location / {
        add_header Upgrade websocket always;
        add_header Connection Upgrade always;
        add_header Sec-WebSocket-Accept 's3pPLMBiTxaQ9kYGzzhZRbK+xOo=' always;
        add_header X-Probe-Origin $http_origin always;
        add_header X-Probe-Upgrade $http_upgrade always;
        add_header X-Probe-Connection $http_connection always;
        return 101;
    }
}
'''.replace('REQUEST_UUID', REQUEST_ID)
    return ('worker_processes 1;\npid /tmp/nginx.pid;\nerror_log /dev/null crit;\n'
            'events { worker_connections 128; }\nhttp {\ninclude /etc/nginx/mime.types;\n'
            + config + stub + '\n}\n')


def main():
    require((ROOT / 'frontend/dist/index.html').is_file(), 'BUILD_REQUIRED')
    verify_nginx_image()
    container = None
    with tempfile.TemporaryDirectory(prefix='diagnosys-phase11-proxy-') as temporary:
        work = Path(temporary)
        work.chmod(0o755)
        config = work / 'nginx.conf'
        config.write_text(configuration())
        config.chmod(0o644)
        static = work / 'static'
        static.mkdir(mode=0o755)
        (static / 'probe.css').write_text('/* synthetic static probe */')
        mounts = ['--mount', f'type=bind,source={config},target=/etc/nginx/nginx.conf,readonly',
                  '--mount', f'type=bind,source={ROOT / "frontend/dist"},target=/srv/diagnosys/frontend/app,readonly',
                  '--mount', f'type=bind,source={static},target=/srv/diagnosys/static,readonly']
        shared = ['--pull=never', '--read-only', '--tmpfs', '/tmp', '--tmpfs', '/var/cache/nginx',
                  *mounts, '--entrypoint', 'nginx']
        docker('run', '--rm', *shared, NGINX_IMAGE_REFERENCE, '-t')
        try:
            container = docker('run', '--detach', '--rm', '-p', '127.0.0.1::8080',
                               '-p', '127.0.0.1::8081', *shared, NGINX_IMAGE_REFERENCE, '-g', 'daemon off;')
            require(bool(re.fullmatch('[a-f0-9]{64}', container)), 'OWNED_CONTAINER_ID')
            for attempt in range(30):
                published = json.loads(docker('inspect', '--format', '{{json .NetworkSettings.Ports}}', container))
                if published.get('8080/tcp') and published.get('8081/tcp'):
                    break
                time.sleep(0.1)
            require(bool(published.get('8080/tcp') and published.get('8081/tcp')), 'LOOPBACK_PORT_PUBLICATION')
            http_port = int(published['8080/tcp'][0]['HostPort'])
            app_port = int(published['8081/tcp'][0]['HostPort'])
            for attempt in range(30):
                try:
                    result = exchange(app_port, '/health/live/')
                    if result[0] == 200:
                        break
                except (OSError, http.client.HTTPException):
                    pass
                time.sleep(0.1)
            print(run_checks(f'http://127.0.0.1:{app_port}', True, HOST))
            status, headers, _ = exchange(http_port, '/app/login?synthetic=1')
            require(status == 301 and headers['location'] == f'https://{HOST}/app/login?synthetic=1', 'CANONICAL_HTTPS_REDIRECT')
            try:
                exchange(http_port, '/', extra={'Host': 'untrusted.example.invalid'})
            except http.client.RemoteDisconnected:
                pass
            else:
                raise SmokeFailure('HOST_REJECTION')
            require(exchange(app_port, '/legacy-probe')[0] == 200, 'LEGACY_PROXY')
            status, headers, _ = exchange(app_port, '/static/probe.css')
            require(status == 200 and 'text/css' in headers['content-type'], 'DJANGO_STATIC')
            require(headers.get('server') == 'nginx', 'SERVER_VERSION_SUPPRESSED')
            status, _, body = exchange(app_port, '/api/phase11-headers', extra={
                'X-Forwarded-Proto': 'http', 'X-Forwarded-For': '192.0.2.99',
                'X-Request-ID': SENTINEL, 'Forwarded': SENTINEL,
                'X-Forwarded-Host': SENTINEL, 'X-Forwarded-Port': '1234'})
            observed = json.loads(body)
            require(status == 200 and observed['host'] == HOST and observed['scheme'] == 'https'
                    and observed['client'] != '192.0.2.99'
                    and all(observed[key] == '' for key in ('id', 'forwarded', 'forwarded_host', 'forwarded_port')), 'FORWARDED_HEADER_OVERWRITE')
            status, headers, _ = exchange(app_port, '/ws/synthetic/', extra={
                'Upgrade': 'websocket', 'Connection': 'Upgrade', 'Origin': f'https://{HOST}',
                'Sec-WebSocket-Key': 'dGhlIHNhbXBsZSBub25jZQ==', 'Sec-WebSocket-Version': '13'})
            require(status == 101 and headers['upgrade'].lower() == 'websocket'
                    and headers['sec-websocket-accept'] == 's3pPLMBiTxaQ9kYGzzhZRbK+xOo='
                    and headers['x-probe-origin'] == f'https://{HOST}'
                    and headers['x-probe-upgrade'].lower() == 'websocket'
                    and headers['x-probe-connection'].lower() == 'upgrade', 'WEBSOCKET_UPGRADE_PROXY')
            require(exchange(app_port, '/api/synthetic-body', 'POST', b'x' * LIMIT)[0] == 200, 'BODY_AT_LIMIT')
            # Send headers only: Nginx rejects an oversized declared body before reading it.
            require(exchange(app_port, '/api/synthetic-body', 'POST', extra={
                'Content-Length': str(LIMIT + 1)})[0] == 413, 'BODY_OVER_LIMIT')
            exchange(app_port, f'/legacy/{SENTINEL}?password={SENTINEL}', extra={
                'Authorization': SENTINEL, 'Cookie': SENTINEL, 'Referer': SENTINEL})
            logs = docker('logs', container)
            require(SENTINEL not in logs and '192.0.2.99' not in logs
                    and '/legacy/' not in logs and '/api/' not in logs, 'PROXY_LOG_PRIVACY')
            records = [json.loads(line) for line in logs.splitlines()]
            require(records and all(set(record) == {'time', 'method', 'route', 'status',
                    'request_id', 'duration'} for record in records), 'PROXY_LOG_ALLOWLIST')
            require(any(record['request_id'] == REQUEST_ID for record in records), 'PROXY_LOG_CORRELATION')
            docker('stop', '--time', '2', container)
            container = None
            print('NGINX_ROUTING_HEADERS_BODY_WEBSOCKET_PRIVACY=PASS')
        finally:
            if container:
                docker('stop', '--time', '2', container)
    print('REAL_TLS_CERTIFICATE_CHAIN=MANUAL_ACTION_REQUIRED')
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (SmokeFailure, OSError, subprocess.TimeoutExpired, http.client.HTTPException):
        raise SystemExit('LOCAL_PROXY_GATE=FAIL (no request/configuration values printed)') from None
