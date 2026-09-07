# Phase 4 pre-change baseline

Captured after the mandatory Phase 3D security gate and independent complete
suite passed, and before any Phase 4 cleanup change.

## Technology and test baseline

| Control | Result |
| --- | --- |
| Python | 3.11.16 |
| Django | 5.1.4 |
| PostgreSQL server | 17.5 |
| Phase 3D security gate | PASS |
| Independent complete suite | 151 passed, 0 failed, 0 xfailed |
| Known security failures | 0 |

The gate also reconfirmed 51 characterization, 88 security-baseline and 12
security-hardening tests. Only the two documented HSTS deployment warnings and
the carried import-loader/Channels deprecation warnings were emitted.

## Repository identity and status

| Field | Pre-change value |
| --- | --- |
| Branch | `main` |
| HEAD | `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Staged paths | 0 |
| Porcelain status entries | 95 |
| Tracked modified paths | 54 |
| Tracked deleted paths | 18 |
| Untracked physical files | 138 |
| Clinical-media status entries | 20 |
| Tracked diff | 72 files changed, 716 insertions, 1762 deletions |

The dirty worktree contains pre-existing user work, generated artifacts,
protected legacy data and the uncommitted audit/Phase 1–3D baseline. No file was
staged, reset, restored, stashed, cleaned, merged, rebased, committed or pushed.
Clinical media paths are deliberately redacted.

## Protected-target fingerprints

| Target | Pre-change fingerprint / aggregate |
| --- | --- |
| `diagnosysdb` data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| `diagnosysdb` schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Real-media content manifest | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` |
| Real-media file count | 487 |
| Runtime aggregate | 8 users, 8 companies, 39 patients, 163 exams, 4336 samples, 72 migration records |
| Disposable `test_diagnosys*` databases after teardown | 0 |

The PostgreSQL operations were read-only dumps/catalog queries. Tests used only
the local disposable PostgreSQL database and process-owned temporary media.
