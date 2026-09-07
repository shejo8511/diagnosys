# Phase 3A regression results

## Test results

| Execution | Result |
| --- | --- |
| pre-change characterization | 51 passed |
| pre-change security | 6 passed, 22 xfailed |
| focused vulnerable tests before fix (`--runxfail`) | 3 failed |
| focused vulnerable tests after fix (`--runxfail`) | 3 passed |
| post-change characterization | 51 passed |
| post-change security | 19 passed, 19 xfailed |
| post-change strict security | 19 passed, 19 deferred failures |
| complete suite | 70 passed, 19 xfailed |

`NEW_SECURITY_FAILURES = 0` and no characterization test changed.

## Coverage

| Scope | Phase 2 | Phase 3A | Change |
| --- | ---: | ---: | ---: |
| total | 73.13% | 73.30% | +0.17 pp |
| user app | 47.77% | 47.77% | 0.00 pp |
| company app | 83.58% | 83.74% | +0.16 pp |

The new `company/authorization.py` is 88% covered. The two uncovered branches
are anonymous queryset branches protected at endpoint level by `login_required`;
anonymous endpoint behavior is nevertheless covered.

## Schema and lifecycle

- `makemigrations --check --dry-run`: exit 0, `No changes detected`.
- The warning that `test_diagnosys_phase2` did not exist during the dry run is
  expected because the disposable database had already been destroyed.
- Models changed: no.
- Migrations created: 0.
- Final disposable database catalog count: 0.

## Protected-target integrity

The before/after hashes are identical:

- `diagnosysdb` data:
  `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168`
- `diagnosysdb` schema:
  `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba`
- SQLite:
  `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d`
- real media manifest:
  `3f8a7d13f9c2bee4cd419a6ad15723ccad7345b8c6ecd959302c2d550035ca4f`

The main aggregate remains 8 users, 8 companies, 39 patients, 163 exams, 4336
samples, and 72 migration records.

## Protected migrations

All nine Phase 2 hashes match. No migration file was changed, staged, or
created.
