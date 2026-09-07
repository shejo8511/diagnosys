# Phase 7 API authentication decision

## Current decision

| Concern | Phase 7 decision |
| --- | --- |
| Primary authentication | Django `SessionAuthentication` |
| Mutation protection | Django CSRF, enforced with production-equivalent tests |
| Default permission | authenticated |
| Basic authentication | disabled |
| JWT | not installed or implemented |
| OAuth/OIDC provider | not installed or implemented |
| Origin model | same origin |
| CORS dependency | none |

The public CSRF-bootstrap GET and CSRF-protected session-creation POST are
explicit authentication bootstrap exceptions. Domain resources remain private
by default. Session deletion and every authenticated mutation require CSRF.

DRF SessionAuthentication intentionally produces a 403 response when no
authenticated session is available because it does not advertise a
`WWW-Authenticate` challenge. The error payload still uses the stable
`authentication_required` application code.

CSRF tests must use Django/DRF clients with `enforce_csrf_checks=True` and a
real token/cookie pair. `force_authenticate` is unsuitable evidence for this
boundary.

## Future evolution

- first-party same-origin browser: retain Session + CSRF;
- separated browser deployment: decide exact origins and CORS/credential
  policy before adding middleware;
- mobile/external clients: evaluate a standards-based OAuth2/OpenID Connect
  provider, access-token audience/scope, refresh/revocation and device/session
  lifecycle;
- do not treat an application-issued long-lived JWT as the default solution.

`API_AUTHENTICATION_DECISION_STATUS = PASS`
