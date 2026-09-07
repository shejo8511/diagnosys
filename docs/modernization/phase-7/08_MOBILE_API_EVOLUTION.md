# Phase 7 mobile API evolution

## Phase 7 boundary

The current API is a first-party, same-origin browser API using Django Session
Authentication and CSRF. It is not presented as a mobile/external token
contract. JWT, OAuth provider, Basic authentication, CORS middleware and a
mobile application are absent.

## Future decision work

Before a mobile or external client is authorized, evaluate:

1. an external or separately operated OAuth2/OpenID Connect provider;
2. authorization-code flow with PKCE for public clients;
3. access-token issuer, audience, scope and short lifetime;
4. refresh-token rotation, reuse detection and revocation;
5. device/session inventory, user logout and administrative revocation;
6. secure OS credential storage and compromised-device posture;
7. tenant/role claims versus server-side policy revalidation;
8. capture upload size, retry/idempotency and constrained-network behavior;
9. clinical data caching, offline storage and remote wipe policy;
10. rate limits, audit events and incident-response observability.

Existing Phase 6 services/selectors remain the business boundary regardless of
the future authenticator. A mobile mechanism must not encode authorization
solely in token claims or bypass server-side tenant policies.

`OAUTH_OIDC_FUTURE_PLAN = DOCUMENTED`

`MOBILE_TOKEN_AUTH_IMPLEMENTED = NO`
