# Phase 8C Patient Create API contract

Reviewed from the Phase 7 serializer/view/tests, Patient service/selectors,
standard API exception handler, and legacy write path. The database model was
not used as the frontend contract.

## Request

`POST /api/v1/patients/` accepts JSON with exactly the consumed write shape:

| Field | DRF type | Required | Nullable | Transport constraint |
| --- | --- | --- | --- | --- |
| `identification` | string | yes | no | non-blank, maximum 10 characters |
| `full_name` | string | yes | no | non-blank, maximum 1000 characters |
| `birthday` | ISO date string | yes | no | valid date |

There are no optional fields. `id`, `age`, `company`, `company_id`, User/
ownership, timestamps, enabled state, Exam data, or storage paths are not
write fields and must not be sent by React. Company is derived from the
authenticated actor with `company_for_actor`; the service re-authorizes that
Company before writing.

The browser uses Django SessionAuthentication and must first obtain the masked
token through `GET /api/v1/auth/csrf/`, then send the Patient request with
same-origin credentials, JSON content type, and `X-CSRFToken`. Missing or
invalid CSRF is a sanitized 403 and produces no Patient.

## Success and duplicate semantics

`get_or_create_patient` is the existing application service. Identity is the
exact Patient identification within the actor-authorized Company:

- absent identifier in that Company: create, derive age/Company/ownership,
  return the Patient with HTTP 201;
- existing identifier in that Company: return the existing Patient unchanged
  with HTTP 200; submitted name/birthday are ignored;
- foreign Company identifiers cannot be selected or assigned by a normal
  actor.

This is get-or-create, not distributed idempotency. The response in either
success case is the read-only Patient representation:

`id`, `full_name`, `identification`, nullable `birthday`, nullable `age`,
nullable `date_creation`, nullable `date_updated`, and `enabled`.

## Errors

| Condition | Status/code | Frontend behavior |
| --- | --- | --- |
| required/blank/max/date input | 400 `validation_error` | safe `details[field]` messages associated to fields |
| missing/invalid session or CSRF | 403 authentication/permission category | global session recovery or sanitized write failure; no replay |
| actor has no current Company | 409 `conflict` | sanitized general form error |
| network result unknown | local status 0 `network_error` | explicitly ambiguous result; no retry |
| unexpected server problem | 500 `server_error` | sanitized general form error |

The endpoint never accepts Patient update semantics. It uses no PATCH, PUT,
DELETE, optimistic client record, Company payload, or idempotency key.

`REQUEST_FIELDS = identification, full_name, birthday`

`BACKEND_DUPLICATE_SEMANTICS = GET_OR_CREATE_WITHIN_AUTHORIZED_COMPANY`

`SUCCESS_STATUS = 201_NEW_OR_200_REUSED`

`API_CONTRACT_GAP = NONE`

`PATIENT_CREATE_API_CONTRACT_STATUS = PASS`
