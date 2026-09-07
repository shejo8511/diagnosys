# Phase 8E backend security validation

## Report-file contract coverage

Seven new API tests cover authorized exact PDF bytes and headers, anonymous
denial, cross-tenant neutral denial, missing report, missing Exam, established
platform-wide superuser scope and rejection of a stored traversal value. The
authorized case snapshots the Exam row and every temporary media file before
the request and proves they are unchanged afterward.

The new tests plus the six established reporting API tests pass together:
`13 passed`. The response contract is `application/pdf`, generic inline
`clinical-report.pdf`, `private, no-store`, `Pragma: no-cache`, `nosniff`,
exact Content-Length and no ETag/Last-Modified. No business service, selector,
model, serializer, route or report-generation behavior changed.

## Definitive gates

| Gate | Result |
| --- | --- |
| `manage.py check` | PASS, 0 issues |
| migration drift | none |
| independent full suite | 244 PASS in 840.25 s |
| characterization | 52 PASS in 212.78 s |
| security baseline with `--runxfail` | 88 PASS in 381.56 s |
| production hardening | 13 PASS in 26.57 s |
| security-gate full suite | 244 PASS in 842.19 s |
| security gate | `DIAGNOSYS_SECURITY_GATE=PASS` |
| known security failures / XFAIL | 0 / 0 |
| `pip check` | PASS |

The production deploy check retains exactly the accepted external-policy
warnings `security.W005` and `security.W021`. The disposable PostgreSQL test
database was removed after each lifecycle; zero `test_diagnosys*` databases
remain.

`REPORT_SECURITY_TESTS = PASS`

`BACKEND_SECURITY_VALIDATION_STATUS = PASS`
