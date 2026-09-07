# Production logging and health policy

Production logs must contain no passwords, tokens, cookies/session identifiers,
CSRF values, patient names/identification, clinical image/PDF content, request
bodies, query strings, arbitrary paths or tracebacks containing such values.
No external logging provider is introduced.

Application `SafeJsonFormatter` emits only UTC time, canonical level, a fixed
event category, UUID correlation and optional bounded integer status. It never
formats message/args/exception/stack, logger-name input, request data or arbitrary
extras. Unknown events become `application_event`; invalid IDs are omitted as
null. Existing request middleware still creates X-Request-ID and ignores client
IDs. API errors retain the in-context request ID; service/startup records may
have generated context IDs and must not be assumed to represent HTTP requests.

Production LOGGING replaces handlers for Django/application/server loggers and
routes root output through the same allowlist. No AdminEmailHandler, raw access
log or external transport is configured. Gunicorn uses that configuration with
accesslog disabled. Daphne launcher suppresses access output and uses verbosity
0; application logging is configured by production Django. Unexpected API
exceptions no longer call logger.exception even outside production formatting.

Nginx logs only time, allowlisted method, fixed route category, status, validated
upstream UUID and duration. No raw URI/arguments, remote address, Host, Referer,
user-agent, cookie, auth header or upstream URL is logged. `/static/` access
logging is off; `server_tokens off` suppresses public Nginx version banners.
Native Nginx per-request error logs cannot apply this field
allowlist: they are explicitly disabled (`/dev/null crit`) in this reference.
This sacrifices detailed error diagnostics. It is an intentional privacy
tradeoff, not a claim that native logs redact themselves. See
[Nginx access logging](https://nginx.org/en/docs/http/ngx_http_log_module.html).

Operators monitor aggregate 4xx/5xx/413/429 rates, latency, service restart
counts, liveness, private readiness, DB connection capacity, disk/backups and
certificate expiry. Choose alert thresholds and log retention with Security;
no external provider or scheduler is installed here. Restrict log access,
encrypt storage/backups and bound disk use. Do not enable DEBUG, raw Nginx
error/access logs, traceback capture or request-body tracing on clinical traffic
to investigate a failure. Reproduce using synthetic inputs and request IDs.

Review covered API exceptions, application service/view log/print paths and
active capture/registration browser logging. Active browser error messages no
longer echo XHR responseText or error objects. The old commented capture script
is inactive. This is not a guarantee about an operator-added provider/agent or
browser extension; such additions require their own privacy review.

Synthetic tests: login failure, Patient Create validation failure, capture
internal error and report internal error each assert status, UUID correlation,
nonempty structured logs and absence of private sentinels. Separate formatter
tests inject secrets into message, args, traceback, stack, request and extras.
Local Nginx probes inject fake path/query/header secrets and check actual log
output keys and correlation, without printing captured request contents.

Health endpoints are minimal/no-store; liveness performs no DB work. Readiness
is loopback-only and public ingress denies it. SELECT 1 verifies reachability
only, not backup freshness, migrations, storage or clinical workflow readiness.
