# Production environment contract

2026-09-05. Code/configuration contract, NOT a configured production environment.
Owner roles below require named assignees before cutover. Examples are formats,
not usable credentials. `.env.example` is never loaded automatically.

| NAME | PURPOSE | REQUIRED | SECRET | EXAMPLE_FORMAT | DEFAULT_ALLOWED | PRODUCTION_DEFAULT_ALLOWED | VALIDATION | OWNER |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DJANGO_SETTINGS_MODULE | Select hardened settings | Yes | No | exam_core.settings_production | Launcher only | Exact production module | Launcher rejects other modules | Release |
| DEBUG / DJANGO_DEBUG | Reject inherited development mode | Optional | No | false | False | False only | If present: false or 0, case-insensitive | Release |
| DJANGO_SECRET_KEY | Session/signing key | Yes | Yes | Secret-manager reference; example empty | No | No | >=50 UTF-8 bytes, >=5 distinct characters, no known placeholder/insecure prefix/whitespace; cryptographic generation separately required | Security |
| DB_NAME | PostgreSQL database | Yes | No | approved database name | No | No | Nonblank, engine fixed PostgreSQL | DBA |
| DB_USER | Restricted application role | Yes | No | approved role name | No | No | Nonblank; actual least privilege manual | DBA |
| DB_PASSWORD | Database authentication | Yes | Yes | Secret-manager reference; example empty | No | No | Nonblank; correct credential/revocation/HBA manual | DBA/Security |
| DB_HOST | Private database endpoint | Yes | No | db.example.invalid | No | No | Nonblank; private routing manual | DBA/Network |
| DB_PORT | PostgreSQL listener | Yes | No | 5432 | No | No | ASCII decimal 1..65535 | DBA |
| DATABASE_URL | Alternative URL configuration | No; unsupported | Potentially | Omit | Empty | Empty only | Nonempty rejected; cannot silently select another DB | Release |
| DJANGO_ALLOWED_HOSTS | Exact ingress hosts; maps to ALLOWED_HOSTS | Yes | No | app.example.invalid | No | No | Nonempty CSV of DNS FQDNs; no wildcard, IP, localhost, scheme or port | Network |
| DJANGO_CSRF_TRUSTED_ORIGINS | Maps to CSRF_TRUSTED_ORIGINS | Yes | No | https://app.example.invalid | No | No | Exact HTTPS origins matching allowed hosts, default/443 only, no path/query/userinfo/wildcard | Security/Network |
| TRUST_PROXY_HEADERS | Enable trusted HTTPS/client forwarding | Yes | No | false before network signoff | No | No implicit trust | Exactly true/false; true requires private-backend acknowledgement | Network/Security |
| DIAGNOSYS_PRIVATE_BACKEND_CONFIRMED | Explicit operator acknowledgement | Conditional with proxy trust | No | false | False | False until topology verified | Exactly true/false; declaration is NOT proof of firewall isolation | Network |
| RATE_LIMIT_HASH_KEY | Independent HMAC key | Yes | Yes | Secret-manager reference; example empty | No | No | >=32 bytes, placeholder checks, distinct from Django key | Security |
| DIAGNOSYS_MAX_BODY_BYTES | Shared Nginx body / Django data-field limit | Optional | No | 2621440 | 2621440 | Interim bounded default | Integer 2621440..16777216; render/start from SAME release input | Product/Release |
| DIAGNOSYS_SERVER_NAME | Nginx canonical FQDN | Renderer: yes | No | app.example.invalid | No | No | Exact injection-safe DNS name; must match Django/CSRF | Network |
| DIAGNOSYS_TLS_CERTIFICATE_PATH | External full-chain location | Renderer: yes | No; certificate not versioned | /etc/diagnosys/tls/fullchain.pem | No | No | Absolute injection-safe path; file/chain/expiry checked externally | Network/Security |
| DIAGNOSYS_TLS_PRIVATE_KEY_PATH | External private-key location | Renderer: yes | Path no; contents yes | /etc/diagnosys/tls/privkey.pem | No | No | Absolute injection-safe path, distinct from certificate; never read by renderer | Security |
| VITE_APP_BASE_PATH | Public frontend build base | Optional | No | /app/ | /app/ | /app/ only for this reference | Vite normalization; smoke validates emitted /app/assets paths | Frontend/Release |
| VITE_DEV_BACKEND_URL | Development-only proxy target | No | No | http://localhost:8000 | Local development | Not production routing | http/https URL; omit at production build | Frontend |
| PYTHON_BIN | Launcher interpreter | Optional | No | absolute release-venv/bin/python | python | Only with controlled PATH | Operator verifies 3.13.15 runtime and installed lock | Release |
| GUNICORN_CMD_ARGS | Gunicorn environment overrides | No | No | Omit | Unset | No | Launcher clears it so bind/log policy cannot be overridden accidentally | Release |
| External integration keys | Provider integrations | None found in active runtime env reads | If introduced: yes | No invented key/value | No assumed key | Owner inventory required | Application scan found none; adjacent external key consumer UNKNOWN | Security/Product |

All positive optional rate overrides are listed below. Each variable is nonsecret,
not required, accepts a positive integer, and allows the listed established default
in production. Owner: Security/Product. This phase does NOT change any default,
limiter algorithm, key, fixed wall-clock semantics, 429 behavior or Phase 11A tests.

| NAME | PURPOSE | EXAMPLE_FORMAT / DEFAULT_ALLOWED / PRODUCTION_DEFAULT_ALLOWED |
| --- | --- | --- |
| RATE_LIMIT_AUTH_LOGIN_LIMIT | Login attempts/window | 10 |
| RATE_LIMIT_AUTH_LOGIN_WINDOW_SECONDS | Login window | 300 |
| RATE_LIMIT_PASSWORD_CHANGE_LIMIT | Password changes/window | 5 |
| RATE_LIMIT_PASSWORD_CHANGE_WINDOW_SECONDS | Password window | 900 |
| RATE_LIMIT_PATIENT_CREATE_LIMIT | Patient creates/window | 30 |
| RATE_LIMIT_PATIENT_CREATE_WINDOW_SECONDS | Patient window | 60 |
| RATE_LIMIT_EXAM_CREATE_LIMIT | Exam creates/window | 20 |
| RATE_LIMIT_EXAM_CREATE_WINDOW_SECONDS | Exam window | 60 |
| RATE_LIMIT_CAPTURE_LIMIT | Captures/window | 120 |
| RATE_LIMIT_CAPTURE_WINDOW_SECONDS | Capture window | 60 |
| RATE_LIMIT_REPORT_GENERATION_LIMIT | Reports/window | 10 |
| RATE_LIMIT_REPORT_GENERATION_WINDOW_SECONDS | Report window | 300 |

## Fixed deployment decisions

PostgreSQL connection timeout is 5 seconds. This single-host reference requires
private PostgreSQL or a secured database transport configured and verified by
the DBA; no public database listener is acceptable. This phase did not configure
database TLS or remote infrastructure. Password-authentication enforcement is
not proven by the local cluster's trust-equivalent authentication.

Public static root `/srv/diagnosys/static`; React root `/srv/diagnosys/frontend/app`.
Private persistent media MUST be mounted at the release's `BASE_DIR/media`:
legacy report construction still uses `BASE_DIR` plus its media URL. Do not
change only MEDIA_ROOT or move existing data during deployment preparation.

`TEST_*`, `PIP_AUDIT_BIN` and isolated database inputs belong to local gates only,
never production runtime. No secret may be placed in `VITE_*` (bundled publicly).
Shape checks cannot prove entropy, rotation, account ownership or valid DNS.
Actual values remain NOT_CONFIGURED and require the manual checklist.

Evidence: production settings tests, operational settings tests, safe renderer
tests and the local proxy smoke. W005/W021 remain intentional HSTS decisions.
