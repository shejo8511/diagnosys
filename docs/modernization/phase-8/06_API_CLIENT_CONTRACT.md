# Phase 8 API client contract

## Transport

- base path is the constant `/api/v1`;
- callers pass only absolute local suffixes such as `/patients/`; protocol or
  protocol-relative inputs are rejected;
- native `fetch` is centralized in `src/api/client.ts`;
- `credentials` is forcibly `same-origin` and `Accept` is JSON;
- request headers may be extended but cannot switch credential mode;
- feature components cannot call transport directly.

Successful JSON is typed at the explicit feature boundary. The client does
not attempt runtime model discovery or mirror the database. The consumed
manual contracts are only current User, current Company, paginated Patient,
and Patient detail.

## Errors

The existing backend envelope `{error: {code, message, details}}` maps to
`ApiError(status, code, message, details)`. Invalid/malformed bodies receive a
local safe category without copying raw content. Network failure is status 0.
UI helpers map errors to short Spanish messages; 404 text never exposes
tenant ownership.

Query retry is conservative: one retry for an actual network or 5xx failure;
zero retries for 401, 403, 404, other client errors, and every second failure.
Authentication-required errors trigger one global session-expiry callback,
avoiding loops.

## Consumed endpoints

| Client function | Method/path | Use |
| --- | --- | --- |
| `fetchCsrfToken` | `GET /api/v1/auth/csrf/` | ephemeral future-write header |
| `getCurrentUser` | `GET /api/v1/users/current/` | session bootstrap |
| `getCurrentCompany` | `GET /api/v1/company/current/` | shell context |
| `getPatients` | `GET /api/v1/patients/?page=N` | backend-bounded page |
| `getPatient` | `GET /api/v1/patients/{id}/` | authorized detail |

No response shape, status, serializer, API URL, backend selector, service, or
permission was changed for frontend convenience.

`API_CONTRACT_GAP = NONE_FOR_PHASE8_READ_ONLY_SLICE`

`API_CLIENT_CONTRACT_STATUS = PASS`
