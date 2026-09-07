# ADR-004 — Authentication and authorization

## STATUS

Proposed; security remediation is urgent.

## CONTEXT

The browser is same-origin and already uses Django sessions. SimpleJWT is declared but unused. Current failure is missing role/object authorization, not token capability. Future mobile/integrations are planned but absent.

## PROBLEM

Choose web authentication now and a safe evolution path while enforcing tenant isolation.

## ALTERNATIVES

1. Django sessions.
2. JWT issued by DiagnoSys.
3. OAuth2/OIDC now.
4. Sessions now, external OAuth2/OIDC when real clients exist.

## DECISION

Use **Django sessions + Secure/HttpOnly/SameSite cookies + CSRF** for web. Adopt reusable RBAC/capabilities and object policies by Company. Add OAuth2/OIDC via a proper authorization server for future mobile/third parties; do not issue custom JWT now.

## RATIONALE

Same-origin sessions minimize token exposure and preserve current auth. JWT would not fix IDOR and adds refresh/revocation/storage complexity. OIDC is appropriate when external clients/scopes exist.

## CONSEQUENCES

- Unsafe API methods require CSRF.
- Web and API share actor/session.
- Role/permission and audit models must be designed before adding user types.

## RISKS

CSRF exemptions, cookie/proxy misconfiguration, overbroad staff/superuser and authorization enforced only in UI.

## MIGRATION_IMPACT

First close IDOR/public PDF, then formalize policy. Existing password hashes/users remain. JWT/SimpleJWT dependency is removed unless a future ADR reverses this.
