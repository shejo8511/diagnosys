# Phase 3D pre-change baseline

Captured before any Phase 3D production-hardening code or configuration
change.

## Repository state

- Branch: `main`
- HEAD: `c45f19188b3b990dd2fb39a9387204199d6cf261`
- Tracked diff summary: 71 files changed, 674 insertions, 1622 deletions
- Non-media modified status entries: 49
- Non-media deleted status entries: 2
- Non-media untracked status entries: 21
- Pre-existing media status entries: 20
- Staged paths: 0

The dirty worktree contains the preserved audit and Phases 1–3C work plus user
changes. Nothing was staged, reset, restored, stashed, cleaned, merged, or
rebased. Clinical paths and identifiers are intentionally omitted.

## Protected-target baseline

| Target | Pre-change fingerprint / aggregate |
| --- | --- |
| `diagnosysdb` data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| `diagnosysdb` schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Phase 3D real-media content manifest | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` |
| Real-media files | 487 |
| Main aggregate | 8 users, 8 companies, 39 patients, 163 exams, 4336 samples, 72 migrations |

No disposable `test_diagnosys*` PostgreSQL database existed after baseline
teardown.

## Baseline tests

| Suite | Result |
| --- | --- |
| Characterization | 51 passed, 0 failed |
| Security baseline | 88 passed, 0 failed, 0 xfailed |
| Complete suite | 139 passed, 0 failed, 0 xfailed |

Only the carried-forward Python import-loader and Channels `cgi` deprecation
warnings were emitted. No runtime data or real media was used by tests.
