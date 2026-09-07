# Phase 8C CSRF write validation

## Browser flow

1. `createPatient` calls the existing `csrfRequestHeaders()` helper.
2. The helper calls `GET /api/v1/auth/csrf/` through central `apiRequest`.
3. The masked token exists only long enough to construct `X-CSRFToken`.
4. The central client sends `POST /api/v1/patients/` with JSON content type and
   forced `credentials: same-origin`.
5. The token and Patient payload are never persisted or logged.

Frontend adapter tests assert the exact two URLs, method, same-origin
credentials, JSON body and CSRF header. Page tests prove permission denial is
sanitized and the POST is not replayed. Mutation-session failures use the same
one-shot authentication handler as queries.

## Backend authority

The targeted authoritative run passed:

```text
test_patient_creation_requires_csrf_and_derives_company
test_patient_post_reuses_existing_company_identifier
test_patient_service_denies_foreign_company_before_write
3 passed
```

The first test uses `enforce_csrf_checks=True`: POST without a token returns
403 and creates nothing; a masked token from the API allows the POST, produces
201, ignores a forged foreign `company_id`, and assigns the actor's Company.
The full security gate also passes.

No `csrf_exempt`, CORS fallback, token storage, automatic POST retry, backend
security change, or client-editable ownership field was introduced.

`POST_WITHOUT_CSRF = DENIED`

`POST_WITH_VALID_CSRF = PASS`

`TENANT_FORGERY = DENIED`

`CSRF_WRITE_VALIDATION_STATUS = PASS`
