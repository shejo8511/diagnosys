# Phase 7 API and regression test results

Definitive results from the frozen Phase 7 source on 2026-08-30.

| Suite / gate | Result |
| --- | --- |
| Characterization | 52 passed |
| Security baseline strict | 88 passed, 0 xfailed |
| Security hardening | 13 passed |
| Architecture | 14 passed |
| Direct services/selectors | 19 passed |
| API | 46 passed |
| Complete suite | 232 passed |
| Complete suite with coverage | 232 passed |
| Security gate | `DIAGNOSYS_SECURITY_GATE=PASS` |
| Known security failures / XFAIL | 0 / 0 |

## API contract/security coverage

The API suite directly covers:

- JSON/Session/permission settings and absence of browsable HTML rendering;
- public CSRF bootstrap and CSRF-protected session creation/deletion;
- anonymous domain denial and standard 400/403/404/405/500 envelopes;
- Company/User/Patient/Exam/Sample tenant isolation and superuser scope;
- password hashing, cross-tenant denial and non-exposure;
- Company and Patient ownership not being client-forgeable;
- Patient/Exam bounded pagination, filter scope and ordering allowlists;
- nested Exam/Sample mismatch denial before any mutation;
- capture authorization/CSRF before image processing, with zero denied files
  and rows;
- report service reuse without filesystem-path exposure;
- resource-ID PDF/image delivery, cross-tenant denial and path traversal
  rejection;
- one bounded query-count sanity assertion for the Patient list;
- explicit unsupported method and content-negotiation behavior.

## Coverage

Coverage uses the Phase 6 comparable four-app source plus the new
`diagnosys_api` foundation.

| Scope | Statements | Covered | Phase 7 |
| --- | ---: | ---: | ---: |
| User | 256 | 184 | 71.88% |
| Company | 632 | 567 | 89.72% |
| Patient | 365 | 315 | 86.30% |
| Exam | 876 | 688 | 78.54% |
| API foundation only | 50 | 48 | 96.00% |
| all API modules | 453 | 433 | 95.58% |
| **Total** | **2179** | **1802** | **82.70%** |

Phase 6 total was 79.26%; there is no coverage regression.

## Resolved diagnostic findings

1. `PACKAGE_NAME_COLLISION`: a root package initially named `api` collided
   with `tests/api` under pytest import resolution. It was renamed to the
   unambiguous `diagnosys_api`; all 14 architecture and 46 API tests passed.
2. `LEGACY_DRF_DEFAULT_INTERACTION`: the authenticated/JSON-only DRF defaults
   initially changed the characterized legacy `/user/api/login/` adapter.
   That existing endpoint now declares its historical public permission and
   form/JSON parsers explicitly. The versioned `/api/v1/auth/session/` remains
   JSON-only and CSRF-protected.

Neither finding changed a business rule, model, schema, clinical record or
security policy of the new v1 API.

`API_TEST_STATUS = PASS`
