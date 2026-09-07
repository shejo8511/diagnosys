#!/usr/bin/env python3
"""Read-only, credential-free ingress checks. HTTPS certificate verification is mandatory."""

import argparse
from html.parser import HTMLParser
import http.client
import ipaddress
import json
import re
import ssl
from urllib.parse import urlsplit
from uuid import UUID


ROUTES = ('/app/', '/app/login', '/app/patients', '/app/patients/new',
          '/app/patients/1', '/app/exams', '/app/exams/1')
MAX_RESPONSE = 2 * 1024 * 1024


class SmokeFailure(Exception):
    """Only fixed, non-sensitive check names may be returned to the operator."""


def target(base_url, allow_local_http=False, local_host_header=None):
    try:
        parsed = urlsplit(base_url)
        port = parsed.port
        valid = (parsed.hostname and parsed.username is None and parsed.password is None
                 and parsed.path in ('', '/') and not parsed.query and not parsed.fragment)
        local = False
        if parsed.scheme == 'http' and allow_local_http:
            local = ipaddress.ip_address(parsed.hostname).is_loopback
    except (ValueError, TypeError):
        raise SmokeFailure('INVALID_TARGET') from None
    if not valid or (parsed.scheme != 'https' and not local):
        raise SmokeFailure('HTTPS_REQUIRED_OR_EXPLICIT_LOOPBACK_ONLY')
    if local_host_header and (not local or not re.fullmatch(r'[a-z0-9.-]+', local_host_header)):
        raise SmokeFailure('HOST_OVERRIDE_ONLY_FOR_LOCAL_FIXTURE')
    return parsed.scheme, parsed.hostname, port, local_host_header


def request(configuration, route):
    scheme, host, port, host_header = configuration
    headers = {'User-Agent': 'DiagnoSys-read-only-smoke/1', 'Accept': '*/*'}
    if host_header:
        headers['Host'] = host_header
    connection = (http.client.HTTPSConnection(host, port, timeout=10,
                  context=ssl.create_default_context()) if scheme == 'https'
                  else http.client.HTTPConnection(host, port, timeout=10))
    try:
        connection.request('GET', route, headers=headers)
        response = connection.getresponse()
        body = response.read(MAX_RESPONSE + 1)
        if len(body) > MAX_RESPONSE:
            raise SmokeFailure('RESPONSE_TOO_LARGE')
        return response.status, dict((k.lower(), v) for k, v in response.getheaders()), body
    except (OSError, http.client.HTTPException):
        raise SmokeFailure('TRANSPORT_OR_TLS_FAILURE') from None
    finally:
        connection.close()


class AssetParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.assets = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        value = attrs.get('src') if tag == 'script' else (
            attrs.get('href') if tag == 'link' and attrs.get('rel') == 'stylesheet' else None)
        if value is not None:
            if not re.fullmatch(r'/app/assets/[A-Za-z0-9_-]+\.(js|css)', value):
                raise SmokeFailure('ASSET_NOT_SAME_ORIGIN_APP_BASE')
            self.assets.append(value)


def require(condition, name):
    if not condition:
        raise SmokeFailure(name)


def run_checks(base_url, allow_local_http=False, local_host_header=None):
    configuration = target(base_url, allow_local_http, local_host_header)
    reference = None
    for route in ROUTES:
        status, headers, body = request(configuration, route)
        require(status == 200 and 'text/html' in headers.get('content-type', ''), 'SPA_ROUTE')
        require(b'id="root"' in body, 'REACT_ROOT')
        require(headers.get('strict-transport-security') == 'max-age=31536000', 'HSTS')
        policy = headers.get('content-security-policy', '')
        require(all(value in policy for value in ("default-src 'self'", "script-src 'self'",
                "object-src 'none'", "frame-ancestors 'none'"))
                and all(value not in policy for value in ('unsafe-inline', 'unsafe-eval', 'data:')), 'CSP')
        require('no-cache' in headers.get('cache-control', ''), 'HTML_CACHE')
        require(reference is None or body == reference, 'SPA_FALLBACK')
        reference = body
    parser = AssetParser()
    try:
        parser.feed(reference.decode('utf-8'))
    except UnicodeError:
        raise SmokeFailure('INVALID_HTML_ENCODING') from None
    require(any(asset.endswith('.js') for asset in parser.assets)
            and any(asset.endswith('.css') for asset in parser.assets), 'BUILD_ASSETS')
    for asset in parser.assets:
        status, headers, body = request(configuration, asset)
        mime = headers.get('content-type', '')
        require(status == 200 and body and ('javascript' in mime if asset.endswith('.js')
                                         else 'text/css' in mime), 'ASSET_DELIVERY')
        require('immutable' in headers.get('cache-control', ''), 'ASSET_CACHE')
    status, headers, body = request(configuration, '/api/v1/users/current/')
    require(status in (401, 403), 'UNAUTHENTICATED_API')
    try:
        require(str(UUID(headers.get('x-request-id', ''))) == headers['x-request-id'], 'REQUEST_ID')
        require(isinstance(json.loads(body).get('error'), dict), 'API_ERROR_ENVELOPE')
    except (ValueError, KeyError, AttributeError, TypeError):
        raise SmokeFailure('API_ERROR_OR_REQUEST_ID') from None
    status, _, body = request(configuration, '/health/live/')
    require(status == 200 and body.strip() in (b'{"status":"ok"}', b'{"status": "ok"}'), 'LIVENESS')
    for route in ('/media', '/media/phase11-nonexistent-probe', '/health/ready/',
                  '/app/assets/phase11-nonexistent.js'):
        require(request(configuration, route)[0] == 404, 'PRIVATE_OR_MISSING_PATH_DENIAL')
    return 'SMOKE_PASS_LOCAL_HTTP_FIXTURE' if configuration[0] == 'http' else 'SMOKE_PASS_HTTPS'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-url', required=True)
    parser.add_argument('--allow-local-http', action='store_true')
    parser.add_argument('--local-host-header')
    args = parser.parse_args(argv)
    try:
        print(run_checks(args.base_url, args.allow_local_http, args.local_host_header))
    except SmokeFailure as error:
        parser.exit(1, f'SMOKE_FAIL={error}\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
