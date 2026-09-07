# DiagnoSys API v1 contract

## Protocol and version

- base path: `/api/v1/`;
- URL versioning is the only versioning mechanism;
- v1 paths retain trailing slashes and use existing integer identifiers;
- no unversioned business route and no v2 route is introduced;
- backwards-compatible additive fields may be considered within v1; removing,
  renaming or changing meaning/status requires a new explicitly planned
  version or a documented transition.

## Authentication and permissions

- first-party browser clients use Django sessions and CSRF;
- every domain endpoint defaults to `IsAuthenticated`;
- the only public operations are CSRF bootstrap and session creation, because
  a browser cannot establish a protected session without them;
- Basic, token, JWT and OAuth authentication are disabled;
- normal actors see only policy/selector-scoped tenant resources; staff alone
  receives no broader scope; existing superuser platform scope is preserved;
- cross-tenant identifiers resolve as the same `404` used for absent objects.

## Media types and representation

- JSON (`application/json`) is the only API request/response renderer/parser;
- PDF and sample-image resource endpoints return their actual authorized
  binary content type through a domain identifier;
- no local filesystem path, raw storage path, password, credential, secret,
  unrestricted tenant field or `fields="__all__"` representation is exposed;
- dates/timestamps use DRF's ISO-8601 representation under existing timezone
  settings; stored timestamp semantics do not change.

## Validation and errors

All unsuccessful API responses use standard non-2xx status codes and:

```json
{
  "error": {
    "code": "validation_error",
    "message": "Invalid request.",
    "details": {
      "field": ["Description safe for the caller."]
    }
  }
}
```

Implemented categories include `validation_error`,
`authentication_required`, `permission_denied`, `not_found`, `conflict`,
`invalid_state`, `method_not_allowed` and sanitized `server_error`. Details
never contain stack traces, SQL, filesystem paths, secrets or unrelated
clinical data.

Status semantics are 200 for successful reads/updates/actions, 201 only for a
newly created resource, 204 for session deletion, 400 for invalid transport
input, 403 for an absent/invalid session under DRF SessionAuthentication or a
denied non-enumeration-safe operation, 404 for absent/cross-tenant resources,
405 for unsupported methods, and 409 for an actual state conflict.

## Pagination, filtering and ordering

- page-number pagination is mandatory for Patient and Exam lists;
- default page size: 20; client override: `page_size`; maximum: 100;
- response keys are `count`, `next`, `previous`, `results`;
- `search` is the only initial free-text filter and is applied after the
  authorized selector;
- `ordering` accepts endpoint-specific allowlisted values only; an invalid
  value is a validation error, never raw `order_by()` input;
- Company/current, current user and detail/action resources are not paginated.

## Ownership and write contract

Clients cannot post Company ownership for Patient/Exam/Sample/Capture. The
authenticated actor's Company and authorized relation graph are derived or
revalidated by Phase 6 services. API serializers validate transport and
simple relationships; services own meaningful writes and authorization.

Capture initially accepts only the existing base64 data-URL contract. Django's
request-body memory limit remains the infrastructure bound; a clinical image
size policy is still required before production. Multipart is a possible
future additive contract, not implemented now.

Report generation is an action returning resource identifiers/authorized API
URLs. PDF and image bytes are delivered only by exam/sample resource IDs; no
arbitrary `/api/v1/media/<path>` exists.

## Contract generation decision

The explicit contract and endpoint catalog are authoritative in Phase 7.
Machine-readable OpenAPI is not exposed because the installed DRF mechanism
would require optional schema dependencies/configuration not present in the
canonical lock; no runtime library is added solely for documentation.

`API_V1_CONTRACT_STATUS = ADOPTED`
