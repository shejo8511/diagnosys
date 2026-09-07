# Private backend network contract

```text
Internet -> Nginx :443 (and :80 redirect)
                 +-> 127.0.0.1:8000 Gunicorn/Django HTTP
                 +-> 127.0.0.1:8001 one Daphne/Channels process
Private application -> private PostgreSQL
```

This is a SINGLE-HOST reference. Do not publish backend ports or adapt it to
multiple machines/containers without a reviewed private-network design. Only
Nginx is public. Bindings are fixed in `scripts/run_production.sh`; it selects
production settings, clears GUNICORN_CMD_ARGS and disables raw access logs.
Use a dedicated unprivileged application account and supervisor with controlled
PATH, external environment injection, restart policy and restricted filesystem.

The current InMemoryChannelLayer requires one Daphne process for group delivery;
no Redis, Celery or multi-ASGI-worker configuration is introduced. The single
HTTP worker is a conservative reference, NOT a clinical concurrency solution.

Standalone ASGI boot now initializes Django before importing routing/consumers
and their model scopes, reusing that initialized HTTP application. Separate
WSGI and ASGI subprocess tests protect this order; ordinary pytest imports had
already initialized Django and did not expose the cold-start error. Consumer,
origin, authentication, room/group and clinical behavior are unchanged.

Nginx overwrites Host, X-Forwarded-Proto and X-Forwarded-For, strips client
X-Request-ID, Forwarded, X-Forwarded-Host and X-Forwarded-Port. Django generates
the canonical UUID. It never enables USE_X_FORWARDED_HOST/PORT. Set
`TRUST_PROXY_HEADERS=true` AND `DIAGNOSYS_PRIVATE_BACKEND_CONFIRMED=true` only
after verifying isolation. The second flag acknowledges evidence; it cannot
enforce a firewall. Otherwise the proxied HTTPS deployment can redirect-loop.
Django's proxy trust warning supports this strict trust boundary:
[SECURE_PROXY_SSL_HEADER](https://docs.djangoproject.com/en/5.2/ref/settings/#secure-proxy-ssl-header).

Manual validation examples, NOT executed against any real host:

```sh
# On the authorized server: only loopback/private application listeners.
ss -lntp
# From an authorized external probe host: both must FAIL to connect.
nc -vz -w 3 app.example.invalid 8000
nc -vz -w 3 app.example.invalid 8001
# From the application host after secrets/settings are configured:
curl --fail --max-time 10 -H 'Host: app.example.invalid' \
  -H 'X-Forwarded-Proto: https' http://127.0.0.1:8000/health/ready/
```

Record firewall/security-group rules, listener metadata and redacted probe
results with owner/time. Repeat from an independent outside network; a local
curl alone does not prove ports are private. Verify database authentication with
SCRAM/approved policy and minimum grants; do not reuse the local test role's
CREATEDB privilege in production.

Health: `/health/live/` GET/HEAD has minimal status and no database query.
`/health/ready/` uses raw loopback REMOTE_ADDR, SELECT 1, minimal 200/503 and
no-store. Nginx rejects ALL `/health/ready` paths publicly, because proxied
external clients also appear loopback to the backend. No credentials, version,
paths or database details are returned. Connection timeout is 5 seconds; private
probe deadline is 10 seconds. This is reachability, not comprehensive DB health.
