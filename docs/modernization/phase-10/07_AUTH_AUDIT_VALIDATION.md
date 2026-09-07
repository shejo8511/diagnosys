# Authentication audit validation

Existing API endpoints own AUTH_LOGIN_SUCCESS, AUTH_LOGIN_FAILURE and AUTH_LOGOUT.
No new frontend audit writes, backend event integration, table or migration.

Added `tests/api/test_auth_session_lifecycle.py` before completing the React UI:
four isolated PostgreSQL tests passed (13.76 seconds in the focused run).

The audit test performs invalid POST, valid POST and DELETE with real Django
CSRF checking. It compares each response X-Request-ID against its persisted
event UUID; an untrusted incoming request ID is replaced. All three IDs differ.
It asserts source=API, actor/company for success/logout, absent actor/company
for failure, empty metadata and absence of raw username/password/session cookie
values in serialized events.

Additional tests prove known-user/wrong-password and unknown-user errors are
identical; login rotates the anonymous session key and CSRF secret, removes the
old session record and emits HttpOnly/SameSite cookies; confirmed logout deletes
the server session and replay of the old cookie cannot read current user or
patients.

Phase 9 audit failure semantics are preserved: success requires audit persistence
before login; failure and logout use the explicitly documented best-effort
policy. PASS for emitted events under a healthy audit store is not a promise of
guaranteed logout-event durability during audit storage failure.
