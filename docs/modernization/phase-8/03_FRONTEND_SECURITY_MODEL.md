# Phase 8 frontend security model

## Trust boundary

React is a presentation client, never an authorization boundary. It knows the
documented `/api/v1/` JSON contract, not Django models, database tables,
storage paths, tenant relations, or server secrets. Patient scope is decided
only by backend selectors. A detail `404` is rendered as generically
unavailable and never explains whether an identifier belongs to another
Company.

## Origin, session, and CSRF

- browser requests use relative `/api/v1` URLs and `credentials:
  "same-origin"`;
- Vite proxies `/api` to a configurable local Django origin and rewrites the
  development Host/Origin together; the browser still has one origin;
- production must reverse-proxy `/app/` and `/api/` on one external origin;
- no `django-cors-headers`, wildcard origin, JWT, Basic auth, or token store was
  added;
- CSRF is bootstrapped from `GET /api/v1/auth/csrf/` and returned only as an
  ephemeral `X-CSRFToken` header helper; Phase 8 performs no mutation;
- an authentication-required 401/403 triggers one guarded redirect to the
  real legacy `/user/signin/`; only a local path already under `/app/` may be
  included as `next`, preventing an open redirect.

## Client data handling

The production source contains no `localStorage`, `sessionStorage`,
`dangerouslySetInnerHTML`, `console.log`, `console.debug`, backend hostname,
password, secret, raw API-body logging, or persistent patient cache. TanStack
Query retains server state only in process memory and applies no persistence
plugin. React's normal text escaping remains active.

## Error safety and observability

The API client maps network and standard error envelopes into typed errors.
UI messages are selected by status category and do not echo arbitrary bodies,
paths, stack traces, clinical values, or server diagnostics. Render and route
boundaries show sanitized recovery text. A no-op `ClientErrorReporter`
interface identifies a future integration point; Phase 8 installs no Sentry,
analytics, tracking, or clinical logging.

## CSP readiness

Production output uses external hashed JavaScript/CSS assets and native React
event handlers. Source contains no inline handler strings, unsafe HTML, or
explicit eval. A future production CSP can begin with `default-src 'self'`,
`script-src 'self'`, `style-src 'self'`, `img-src 'self' data:`, and
`connect-src 'self'`, then be validated against the actual proxy/static
deployment. Vite development HMR is not the production CSP model. Final CSP,
TLS proxy, and HSTS policy are intentionally not enabled by this phase.

`BACKEND_SECRETS_IN_FRONTEND = 0`

`DANGEROUS_HTML_USAGE = 0`

`FRONTEND_SECURITY_MODEL_STATUS = PASS`
