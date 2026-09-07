# Phase 3C regression results

## Test results

| Execution | Result |
| --- | --- |
| Pre-change characterization | 51 passed, 0 failed |
| Pre-change security baseline | 47 passed, 13 xfailed, 0 unexpected |
| Pre-change strict security | 47 passed, 13 reproduced failures, 0 new failures |
| Focused Phase 3C regression | 73 passed, 0 failed |
| Post-change characterization | 51 passed, 0 failed |
| Post-change security baseline | 88 passed, 0 failed, 0 xfailed |
| Post-change strict security | 88 passed, 0 failed, 0 xfailed |
| Final full suite | 139 passed, 0 failed, 0 xfailed |
| Final full suite with coverage | 139 passed, 0 failed, 0 xfailed |

The only emitted warnings are the existing Python 3.13 `cgi` deprecation in
Channels and Python 3.12 import-loader deprecation. Neither is a test failure or
a Phase 3C dependency change.

## Coverage

| Scope | Phase 3B | Phase 3C | Result |
| --- | ---: | ---: | --- |
| Total | 73.97% | 76.06% (1239/1629) | increased |
| User | 47.77% | 51.54% (117/227) | increased through route/logout behavior |
| Company | 83.71% | 87.29% (419/480) | increased |
| Patient | 88.70% | 88.70% (267/301) | unchanged |
| Exam | 68.31% | 70.21% (436/621) | increased |
| `exam/media_views.py` | N/A | 91% | new protected delivery covered |

## Schema and migrations

- Model files changed in Phase 3C: `0`.
- Migrations created: `0`.
- `manage.py check`: no issues.
- `makemigrations --check --dry-run`: exit 0, `No changes detected`.
- Protected `MUST_BE_VERSIONED` migrations: `9/9` present and every SHA-256
  matches the Phase 2 inventory.
- The expected dry-run warning only reports that the already-destroyed
  disposable database does not exist.

## Protected-target integrity

| Target | Final evidence | Result |
| --- | --- | --- |
| `diagnosysdb` data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` | unchanged / 0 writes |
| `diagnosysdb` schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` | unchanged / 0 writes |
| Main aggregate | 8 users, 8 companies, 39 patients, 163 exams, 4336 samples, 72 migrations | unchanged |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` | unchanged / 0 writes |
| Real media | 20 pre-existing Git status entries remain; tests used temporary media | 0 Phase 3C writes |
| Disposable PostgreSQL databases after teardown | 0 | clean |
| Staged paths | 0 | clean |

Every test used `test_diagnosys_phase2` on PostgreSQL localhost:5434 and the
process-owned test media tree. Runtime data, SQLite, and real clinical files
were not test targets.

## Repository inspection

- Branch and HEAD remain `main` and
  `c45f19188b3b990dd2fb39a9387204199d6cf261`.
- Final global diff summary: 71 files changed, 674 insertions, 1622 deletions.
- Final non-media status: 49 modified, 2 deleted, 21 untracked; media status:
  20; staged paths: 0.
- Phase 3C target files pass `git diff --check`.
- The worktree-wide `git diff --check` still reports only pre-existing
  whitespace in unrelated carried-forward template changes. Those user/earlier
  phase changes were preserved rather than rewritten.

## Phase result

- Explicit project CSRF exemptions: 0.
- Known security failures: 0.
- WebSocket authentication, tenant scope, and Origin: enforced.
- Generic clinical media: authenticated and database-authorized.
- Remaining tenant directory list: superuser-only.
- Duplicate/shadowed/empty routes: removed with resolver regressions.
- Logout: authenticated POST-only with standard CSRF and canonical redirect.
- Phase 3A Company/User and Phase 3B clinical object/PDF protections: green.
