# Authentication security review

Session + CSRF remains the only first-party strategy. No JWT, OAuth, bearer
header, localStorage, sessionStorage, IndexedDB or independent auth authority.
Session cookie is never read by JavaScript. Fresh CSRF headers use the existing
central helper; cookie flags, origins, hosts and server CSRF enforcement are
unchanged. Browser password-manager autocomplete remains enabled.

Both known invalid and nonexistent users receive the same generic UI error.
Backend integration compares complete public error envelopes. No account status,
password correctness detail, request ID or private server message is exposed.
No claim is made to prove absence of every possible network timing side channel.

The React page adds no inline script, external auth script, eval, dangerous HTML,
or CSP relaxation. Existing self-hosted bundle/CSS and production React CSP
remain unchanged. The architecture test's object/embed regex now matches HTML
tag boundaries, avoiding a false positive on TypeScript WeakMap<object, number>
while still rejecting actual embedded HTML objects.

Return paths are treated as untrusted input and centralized; query/form values
never enter returnTo. Rate limiting is enforced by the existing backend; the UI
adds no bypass and no automatic retry. Auth failure on an explicit login is
separate from protected-resource expiry, avoiding redirect loops.

Session cleanup cancels queries, clears both caches, revokes mounted clinical
object URLs, and prevents prior-session mutation callbacks from repopulating
the next user's data. This does not replace server authorization, concurrency
contracts or idempotency policies.

No runtime dependency, lockfile, backend application module, model, migration,
template, cookie setting or proxy rule is changed. Legacy login/logout remain.
Production manual requirements from Phase 9 still apply; a passing automated
gate does not imply readiness for production.
