# Phase 3B regression results

## Test results

| Execution | Result |
| --- | --- |
| Pre-change characterization | 51 passed, 0 failed |
| Pre-change security baseline | 19 passed, 19 xfailed, 0 unexpected |
| Pre-change six 3B findings with `--runxfail` | 6 failed as reproduced vulnerabilities |
| Post-change focused Patient/Exam/PDF characterization | 18 passed |
| Post-change characterization | 51 passed, 0 failed |
| Post-change security baseline | 47 passed, 13 xfailed, 0 unexpected |
| Post-change strict security | 47 passed, 13 deferred failures, 0 new failures |
| Final full suite with coverage | 98 passed, 13 xfailed, 0 unexpected |

Phase 3A fixes remain part of the 47 strict security passes. Six Phase 3B
findings were converted to normal passes. Thirteen failures are exclusively
the documented Phase 3C CSRF, generic-media, and WebSocket findings.

Characterization tests modified: `0`.

## Coverage

| Scope | Phase 3A | Phase 3B | Result |
| --- | ---: | ---: | --- |
| Total | 73.30% | 73.97% (1188/1606) | no regression |
| User | 47.77% | 47.77% (107/224) | unchanged |
| Company | 83.74% | 83.71% (411/491) | effectively unchanged |
| Patient | 88.19% | 88.70% (267/301) | increased |
| Exam | 66.90% | 68.31% (403/590) | increased |
| `patient/authorization.py` | N/A | 100% | covered |

## Schema and migrations

- Model files changed: `0`.
- Migrations created: `0`.
- `makemigrations --check --dry-run`: exit 0, `No changes detected`.
- Protected `MUST_BE_VERSIONED` migrations present: `9/9`.
- All nine SHA-256 values match
  `docs/modernization/phase-2/MIGRATION_FILES_TO_VERSION.md`.
- `MIGRATION_HASH_VALIDATION = PASS`.

The dry-run emitted the expected warning that the already-destroyed disposable
database did not exist; it still completed with no model changes.

## Protected-target integrity

| Target | Final evidence | Result |
| --- | --- | --- |
| `diagnosysdb` data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` | unchanged / 0 writes |
| `diagnosysdb` schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` | unchanged / 0 writes |
| Main aggregate | 8 users, 8 companies, 39 patients, 163 exams, 4336 samples, 72 migrations | unchanged |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` | unchanged / 0 writes |
| Real media | pre/post content manifest and 20 Git status entries identical | 0 writes |
| Disposable PostgreSQL databases after teardown | 0 | clean |
| Staged paths | 0 | clean |

Every test run used `test_diagnosys_phase2` on PostgreSQL localhost:5434 and a
process-owned temporary media tree. No runtime or clinical dataset was used.

## Scope result

- Patient IDOR/read/create ownership: protected.
- Exam list/detail/create/report ownership: protected.
- Sample read/mutation/nested relationships: protected.
- Capture authorization occurs before image processing; denied writes/files: 0.
- Anonymous and cross-tenant PDF access: denied; owner/superuser access: pass.
- Generic media, CSRF, WebSocket, remaining global lists, and route security:
  explicitly deferred to Phase 3C.
- Non-security business logic changed: no.
