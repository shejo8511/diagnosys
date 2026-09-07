# Phase 3D session security review

## Current behavior

The shared settings do not override Django's session lifetime controls, so the
effective defaults are a 1,209,600-second (14-day) cookie age,
`SESSION_EXPIRE_AT_BROWSER_CLOSE=False` and
`SESSION_SAVE_EVERY_REQUEST=False`. Django rotates the session key on login and
flushes the session on logout. Phase 3C additionally established POST+CSRF
logout behavior.

Production now explicitly applies:

| Setting | Value |
| --- | --- |
| `SESSION_COOKIE_SECURE` | `True` |
| `SESSION_COOKIE_HTTPONLY` | `True` |
| `SESSION_COOKIE_SAMESITE` | `Lax` |
| `CSRF_COOKIE_SECURE` | `True` |
| `CSRF_COOKIE_HTTPONLY` | `False` |
| `CSRF_COOKIE_SAMESITE` | `Lax` |

The CSRF cookie remains script-readable to preserve compatibility with current
AJAX patterns while CSRF validation continues on the server. A future frontend
cleanup may switch to HttpOnly only after all asynchronous requests use a
rendered token or another reviewed mechanism.

## Residual decisions

- Security/product owners must decide whether clinical workstations require a
  shorter absolute session lifetime or browser-close expiration.
- An idle timeout should be designed with safe draft/capture handling before
  implementation; Phase 3D did not change clinical workflow semantics.
- Authentication rate limiting, reauthentication for sensitive credential
  changes and centralized session invalidation belong in later scoped work.
- Deployment must use HTTPS end to end (or a correctly configured trusted
  proxy), otherwise secure cookies will not be transmitted.
