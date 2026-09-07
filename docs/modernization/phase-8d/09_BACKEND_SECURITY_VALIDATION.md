# Phase 8D backend security validation

## Endpoint-specific tests

Five new tests use only the disposable PostgreSQL test database and temporary
media:

| Case | Result |
| --- | --- |
| authorized coherent Exam/Sample JPEG | 200 and exact bytes |
| anonymous request | 403 `authentication_required`, no bytes |
| cross-tenant coherent foreign resource | neutral 404, no bytes |
| same-tenant Exam/Sample mismatch | neutral 404 |
| authorized Sample with missing file | neutral 404 |

The successful test also asserts `image/jpeg`, exact Content-Length, generic
inline Content-Disposition, `Cache-Control: private, no-store`,
`Pragma: no-cache`, and `X-Content-Type-Options: nosniff`. Existing tests
continue to reject stored traversal and confirm that no arbitrary API media
path exists.

## Regression gates

| Gate | Final result |
| --- | --- |
| Django check | PASS, 0 issues |
| migration drift | none |
| independent full suite | 237 PASS in 245.59 s |
| characterization | 52 PASS |
| security baseline with `--runxfail` | 88 PASS |
| hardening | 13 PASS |
| security-gate full repetition | 237 PASS in 319.79 s |
| pip check | PASS |
| known security failures / XFAIL | 0 / 0 |
| security gate | `DIAGNOSYS_SECURITY_GATE=PASS` |

Only accepted deployment-dependent `security.W005` and `security.W021`
warnings remain. Selectors, service/model/schema behavior, API URL/serializer,
Channels/Daphne/ASGI and legacy routes are unchanged.

`CLINICAL_MEDIA_SECURITY_TESTS = PASS`

`BACKEND_SECURITY_VALIDATION_STATUS = PASS`
