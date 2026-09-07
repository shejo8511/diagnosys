# Frontend results

Environment: official SHA-256-verified Node 24.20.0, npm 11.19.0, existing
package/lock and installed toolchain. No dependency installation or lock change.

Pre-change: **90 PASS**, 16 files. Post-change: **146 PASS**, 21 files.
New tests: **56**. Failed: **0**. Final local suite: 30.72 seconds.
The completed preproduction gate repeated all 146 tests: PASS in 25.01 seconds.

| New test module | Cases | Evidence |
| --- | ---: | --- |
| session/LoginPage.test.tsx | 17 | semantics, existing session, protected route, real basename, login/cache/return, invalid/CSRF errors, duplicate login/logout, abort, rate deadline, ambiguous recovery, company bootstrap, both blobs, next user and expiry |
| session/returnPath.test.ts | 20 | allow/deny policy, normalization, query stripping, basename conversion |
| session/api.test.ts | 3 | exact credential payload, POST/DELETE, CSRF and no POST on CSRF bootstrap failure |
| api/retryAfter.test.ts | 11 | bounded seconds/date parsing, malformed headers, ApiError propagation |
| session/lifecycle.test.ts | 5 | all-cache expiry once/re-arm, permission denial, stale mutation rejection, canceled late read, logout during awaited success |

The prior 90 cases remain. The router test now asserts React login instead of
the former transient expiry message; the architecture test also checks session
components behind hooks and distinguishes HTML object/embed tags from TypeScript
generic syntax. No regression tests were removed or skipped.

Existing Patient Create (including no write replay), patient/exam read slices,
tenant errors, protected image/PDF fetching and Blob cleanup all remain tested.
Standalone image/PDF tests drove an explicit rendering boundary to prevent
cleared query observers from refetching after expiry.

Typecheck PASS; lint PASS with zero warnings; production build PASS:
160 modules, HTML 0.54 kB (gzip 0.33), CSS 11.18 kB (gzip 2.77),
JS 359.93 kB (gzip 109.78). npm audit: **0 vulnerabilities**, Critical 0, High 0.

## Compiled browser smoke

Headless Chrome 152 loaded the actual dist assets from a loopback-only synthetic
server with the exact Phase 9 enforced React CSP. No live Django/production API
or clinical data was used. Desktop 1280×900 and mobile 390×844 screenshots were
visually inspected; login had no horizontal overflow. The responsive logout
action remains visible instead of inheriting the old hidden user block.

Browser assertions: protected route → safe login return without search values;
keyboard Enter submits exactly one POST with CSRF; successful login returns to
patients; mobile logout sends exactly one DELETE with CSRF; login returns with
empty search and no persistent auth storage. Runtime exceptions 0; CSP
violations 0. This is a compiled-UI smoke against synthetic transport, not a
real TLS/proxy/Django end-to-end deployment claim.

Temporary harness/screenshots: `/tmp/diagnosys-phase10-browser.L0Wkvs/`.
They are local, ephemeral DO_NOT_VERSION evidence, not required build inputs.
The existing preproduction gate repeats all frontend automated checks; final
gate result is recorded in the backend results/checkpoint.
