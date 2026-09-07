# React authentication architecture

The existing `features/session` owns login, logout and current-session hooks.
No parallel auth store, provider, token strategy or dependency is introduced.

| Layer | Responsibility |
| --- | --- |
| `LoginPage.tsx` | Labeled controlled form, password-manager semantics, pending/error/recovery states; no fetch |
| `LogoutButton.tsx` | Explicit accessible action in the existing AppShell |
| `hooks.ts` | Local async login/logout operations and authoritative user/company bootstrap |
| `api.ts` | Exact existing POST/DELETE session API through shared client and fresh CSRF bootstrap |
| `lifecycle.ts` | In-memory, per-QueryClient rendering/cache boundary with monotonically increasing version |
| `SessionGate.tsx` | Protected UI unmount and one React-router replacement to login |
| `app/queryClient.ts` | Protected request expiry, query cancellation, stale-mutation version guard |

Login is a local async mutation **equivalent**, not a TanStack `useMutation`.
TanStack retains mutation variables, which would retain username/password in its
cache. Credentials instead exist only in component state and the in-flight API
call. Password is cleared after every attempt; unmount discards the form and
aborts bootstrap/login requests. There is no persistent storage, console output,
analytics event or frontend audit event.

Sequence: direct current-session check → anonymous form → explicit CSRF GET and
login POST → cancel/clear previous cache → direct current-user GET and company
GET → seed only authoritative context → activate boundary → validated return.
POST response is not used to declare bootstrap complete. Company or network
failure leaves a generic recovery screen; “Comprobar sesión” retries only reads,
never credentials or clinical writes.

Invalid login's `authentication_required` is handled locally, not by the global
protected-query handler. Permission/CSRF denial does not mean session expiry.
Initial status “active” permits the existing protected bootstrap; it is not proof
of authentication. User/company from Django remain the authority.

StrictMode/unmount is guarded with AbortController and version checks. Logout
is not canceled on navigation: only a confirmed response or explicit missing
session clears local state. Ambiguous network/CSRF/server failure stays visibly
unconfirmed and permits explicit retry. No automatic login/logout retry exists.
