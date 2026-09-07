# Phase 8C frontend test results

Final run: Node 24.20.0, npm 11.19.0, React 19.2.8, TypeScript 6.0.3,
Vite 8.2.2, React Router 8.3.1 and TanStack Query 5.102.8.

| Gate | Result |
| --- | --- |
| `npm run typecheck` | PASS |
| `npm run lint` | PASS, 0 warnings |
| `npm test` | 62 PASS, 0 FAIL, 15 files |
| Previous Phase 8B regression | 46 PASS |
| New Phase 8C tests | 16 PASS |

The new coverage is substantive rather than count-only:

- three API adapter tests: CSRF bootstrap/header, exact POST/body/session
  credentials, forbidden ownership omission, 200 reuse and bootstrap failure;
- two mutation-hook tests: no retry after an ambiguous POST failure, targeted
  Patient-list invalidation, confirmed detail seed and unrelated-cache safety;
- ten page tests: route/form/labels/Company context, required/future-date
  presentation errors, persistent-storage absence, pending/disabled/double
  submit, backend field errors, general failure, network ambiguity, CSRF denial,
  success navigation, Cancel and session expiry;
- one router matching test proving `patients/new` is static while a numeric ID
  still reaches Patient Detail.

Existing Patient List/Detail, Exam List/Detail, Session/Company gates, client,
CSRF, routing and architecture tests all remain green. Fixtures and payloads
are synthetic; frontend tests touch no real database or media.

`PREVIOUS_TESTS = 46/46 PASS`

`NEW_PHASE8C_TESTS = 16/16 PASS`

`TOTAL_FRONTEND_TESTS = 62/62 PASS`
