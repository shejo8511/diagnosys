# Phase 5 final regression results

All definitive results below come from the clean `.venv-phase5-verify`
environment under standard CPython 3.13.15 and Django 5.2.17. Test writes were
guarded to dedicated PostgreSQL test databases and temporary media.

## Functional and security suites

| Gate | Phase 4 | Phase 5 | Result |
| --- | ---: | ---: | --- |
| Characterization | 51 passed | 52 passed | PASS; one PDF contract added |
| Security baseline strict (`--runxfail`) | 88 passed, 0 xfailed | 88 passed, 0 xfailed | PASS |
| Security hardening | 13 passed | 13 passed | PASS |
| Full suite | 152 passed | 153 passed | PASS |
| Known security failures | 0 | 0 | PASS |
| Security XFAIL | 0 | 0 | PASS |
| Release security gate | PASS | PASS | PASS |

Authorization coverage remains passing for company tenants, users/passwords,
patients, exams, samples, capture, PDFs, clinical media, CSRF, logout,
WebSocket authentication, WebSocket tenant isolation, and WebSocket Origin.
Existing expectations were not weakened.

## Coverage

Coverage statements and covered-line counts match Phase 4 exactly; the added
test strengthens behavior without changing application source.

| Scope | Statements | Covered | Phase 4 | Phase 5 | Regression |
| --- | ---: | ---: | ---: | ---: | --- |
| `user` | 198 | 117 | 59.09% | 59.09% | NO |
| `company` | 475 | 419 | 88.21% | 88.21% | NO |
| `patient` | 290 | 260 | 89.66% | 89.66% | NO |
| `exam` | 569 | 405 | 71.18% | 71.18% | NO |
| **TOTAL** | **1532** | **1201** | **78.39%** | **78.39%** | **NO** |

## Startup, framework, and rendering

| Control | Result |
| --- | --- |
| Django import / `django.setup()` | PASS / PASS |
| WSGI / ASGI | PASS / PASS |
| Django system check | PASS |
| deploy check | WARN; exactly accepted `security.W005` and `security.W021`, no new warning |
| warnings under `-W default` | 0 project-owned Django/Python compatibility warnings |
| PDF canonical magic/page/text/image | PASS |
| PDF authorization | PASS |
| capture/image behavior | PASS |
| WebSocket behavior/security | PASS |
| URL/form/session/CSRF/password/timezone/ORM tenant behavior | PASS through existing suites |

The deploy warnings retain the Phase 3D decisions: HSTS subdomains and preload
remain disabled until the production domain/TLS scope and rollback
consequences are approved. No setting was relaxed for the upgrade.

## PostgreSQL and migration safety

| Control | Result |
| --- | --- |
| Runtime engine | PostgreSQL only |
| Server | 17.5, unchanged |
| final fresh database | `test_diagnosys_phase5_verify_fresh` |
| fresh migration | PASS; 70 migration-graph rows |
| test database teardown | PASS; no Phase 5 test database remains |
| model changes | 0 |
| new migrations | 0 |
| protected migration files | 9/9 present, 9/9 SHA-256 matches |

## Real-data invariants

| Artifact / invariant | Phase 4 fingerprint | Phase 5 fingerprint/result |
| --- | --- | --- |
| `diagnosysdb` data dump (`--data-only --no-owner --no-acl`) | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` | MATCH |
| `diagnosysdb` schema dump (`--schema-only --no-owner --no-acl`) | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` | MATCH |
| real row aggregates | users 8; companies 8; patients 39; exams 163; samples 4336; migration rows 72 | MATCH |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` | MATCH |
| real media | 487 files; `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` | MATCH |

Therefore:

- `DIAGNOSYSDB_DATA_WRITES = 0`
- `DIAGNOSYSDB_SCHEMA_WRITES = 0`
- `SQLITE_WRITES = 0`
- `REAL_MEDIA_WRITES = 0`

## Dependency and infrastructure regression

| Control | Result |
| --- | --- |
| `pip check` | PASS |
| final live vulnerability audit | 0 Critical / 0 High / 0 Medium / 0 Low |
| Celery installed/bootstrap/settings added | NO |
| Redis / channels-redis installed | NO / NO |
| SQLite runtime fallback | NO |
| legacy SQLite artifact preserved | YES |

## Performance observation

The Phase 4 baseline full-suite sample was 122.17 seconds. The final clean
Phase 5 security-gate full-suite sample was 160.27 seconds; an intermediate
final-platform sample was 141.10 seconds. These non-controlled single samples
are recorded for transparency but are insufficient for a performance claim.
No functional timeout or obvious severe runtime failure occurred.

`FINAL_REGRESSION_STATUS = PASS`
