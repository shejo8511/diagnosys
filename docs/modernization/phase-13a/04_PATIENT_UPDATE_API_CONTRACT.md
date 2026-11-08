# Patient Update API contract

GET /api/v1/patients/{patient_id}/ retains its JSON representation and adds a
strong ETag: `"patient-<id>-v<lock_version>"`. It contains no mutable PII.
PATCH on that URL accepts a partial object with only identification, full_name,
birthday. PUT remains 405. No revision field is added to the JSON response.

| Condition | Result |
| --- | --- |
| Owner / authorized superuser, current revision, mutation | 200, new ETag |
| Identical normalized input / empty object | 200, same ETag, no Patient write or update audit |
| Missing If-Match | 428 / precondition_required |
| One syntactically valid but stale/wrong-Patient ETag | 412 / precondition_failed |
| Malformed, weak, wildcard or multiple ETags | 400 / validation_error, If-Match details |
| Invalid, unknown or read-only input | 400 / validation_error |
| Same-Company identification collision | 409 / patient_identification_conflict, no resource details |
| Foreign, disabled or nonexistent Patient | 404 / not_found |
| Anonymous or failed CSRF | Existing 403 authentication_required / permission_denied |
| Quota exhausted | 429 / rate_limited, Retry-After |
| Mandatory storage/audit outage | Sanitized 500, no Patient mutation |

Session cookies, CSRF and the shared error envelope are unchanged. Unauthorized
targets are resolved before payload/precondition/quota handling. Transport
validation precedes the domain call; valid transport input is revalidated under
transaction locks after the revision check. No mutation retries.

Date handling reuses the existing API DateField: valid calendar date, non-null
and nonblank; no new future-date clinical rule is introduced. Age uses the
existing calculate_age calendar rule only when birthday changes. An unchanged
birthday does not opportunistically rewrite stored age.
