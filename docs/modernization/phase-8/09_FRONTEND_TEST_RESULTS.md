# Phase 8 frontend and regression test results

Definitive results from the final Phase 8 source on 2026-08-30.

## Frontend

| Suite | Tests | Result |
| --- | ---: | --- |
| central API client/error mapping | 6 | PASS |
| CSRF helper/storage behavior | 2 | PASS |
| query retry policy | 4 | PASS |
| session state/expiry | 2 | PASS |
| Company context | 2 | PASS |
| Patient list/loading/empty/error/pagination | 5 | PASS |
| Patient detail/data/404/network/invalid id | 4 | PASS |
| router definition/guard | 2 | PASS |
| architecture/security source rules | 4 | PASS |
| **Total** | **31** | **PASS** |

Vitest executed 9 test files under jsdom in 5.53 seconds. All API fixtures are
synthetic and use `.invalid` identities; native fetch stubs make no real
clinical-data request.

| Frontend gate | Result |
| --- | --- |
| `npm run typecheck` | PASS, 0 TypeScript errors |
| `npm run lint` | PASS, 0 errors/warnings |
| `npm test` | 31 passed, 0 failed |
| `npm run build` | PASS |

## Backend and legacy regression

| Suite / gate | Final result |
| --- | --- |
| Characterization | 52 passed |
| Security baseline strict | 88 passed, 0 xfailed |
| Security hardening | 13 passed |
| Architecture | 14 passed |
| Direct services/selectors | 19 passed |
| API | 46 passed |
| Complete suite with comparable coverage | 232 passed |
| Complete suite inside final security gate | 232 passed |
| Security gate | `DIAGNOSYS_SECURITY_GATE=PASS` |
| Known security failures / XFAIL | 0 / 0 |

Comparable backend coverage is unchanged at 1802/2179 statements, 82.70%.
The API-module scope remains 433/453, 95.58%. A broad diagnostic
`--source=.` report also completed, but the documented comparable scope is the
authoritative phase-to-phase measure.

The tests preserve Django templates/forms/URLs and exercise Channels,
PostgreSQL isolation, temporary media, protected reports, and legacy behavior.

`FRONTEND_TEST_STATUS = PASS`

`LEGACY_FRONTEND = PASS`
