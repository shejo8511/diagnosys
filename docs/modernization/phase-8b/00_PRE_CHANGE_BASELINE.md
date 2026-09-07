# Phase 8B pre-change baseline

Captured on 2026-08-30 before any Phase 8B frontend source, route, test,
package, or Phase 8 strangler-map change.

## Repository identity and provenance

| Field | Value |
| --- | --- |
| Branch | `main` |
| HEAD | `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Porcelain entries | 107 |
| Modified / deleted / untracked | 53 / 19 / 35 |
| Staged paths | 0 |
| Tracked diff | 72 files changed, 772 insertions, 2108 deletions |

The worktree is intentionally dirty from user work and completed uncommitted
modernization phases. Phase 8B owns only its explicit Exam frontend files,
small routing/navigation/shared-component/test changes, the Phase 8
strangler-map update, and `docs/modernization/phase-8b/`. No unrelated path
may be reset, restored, cleaned, staged, committed, merged, or rebased.

## Verified Phase 8 checkpoint to reproduce

| Gate | Phase 8 result |
| --- | --- |
| Backend full / security gate | 232 passed / PASS |
| Backend characterization / security / hardening | 52 / 88 / 13 passed |
| Frontend typecheck / lint / test / build | PASS / PASS / 31 passed / PASS |
| npm Critical / High | 0 / 0 |
| Backend coverage | 82.70%; API modules 95.58% |
| Model/schema changes / migrations | 0 / 0 |
| Protected migrations | 9/9 unchanged |
| Direct frontend runtime/development dependencies | 4 / 17 |

Current React routes are `/app/`, `/app/patients`, and
`/app/patients/:patientId`. Phase 8B may add only read-only Exam list/detail.

## Protected Phase 8B source fingerprints

| Path | Pre-Phase-8B SHA-256 |
| --- | --- |
| `exam/api/serializers.py` | `8d0ccdb4bb5b6543a8a93f09a4df018c3817f95f9525f2eb1de801bbff3955ad` |
| `exam/api/views.py` | `c124adf5d80c3416be12b5304c997fc3f64a6d258f186b58da39d96dcf4c67a8` |
| `exam/api/urls.py` | `68e2d95cbe7cae3e4d7e745db3f5f1ba56d0006950a9dd9334aa93c7803ed0dd` |
| `tests/api/test_exam_api.py` | `fb4a09ca5dbfec136eb32d80703894e43357a3a507d391fecb101a1f7f159648` |
| `frontend/package.json` | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` |
| `frontend/package-lock.json` | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` |
| `frontend/src/app/router.tsx` | `909d52c34b06480916a08a87085722997cfa7880b670667ceae36737dab8737c` |
| `frontend/src/app/AppShell.tsx` | `d686dc07c6392510c04bc4840c8b8e81f1e331b2dc44ff504474f21e2c82ff2f` |
| `frontend/src/test/architecture.test.ts` | `38f2865fca73ce24e35ffe0789c18b770b8e3a324ff20d40496c27fdfe08e703` |
| Phase 8 strangler map | `5acc34c79aeaa92d77ea74890febe6697b8fefddbd52cb7b463a40b595aef61f` |

The 49 versionable Phase 8 frontend files have the aggregate fingerprint
`507bd21cb3ceabb0b069fabc9dc47a55d0f1a5171ba48c0b96eeb21b123d5bfe`.
Package metadata and lock must remain byte-identical because Phase 8B permits
zero new runtime dependencies and requires no tooling dependency.

## Data and file invariants

| Artifact | Pre-Phase-8B value |
| --- | --- |
| PostgreSQL production data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| PostgreSQL production schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Real media fingerprint / files | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 |

Frontend tests must use synthetic Exam fixtures and fetch stubs. Backend tests
remain confined to the guarded PostgreSQL test database and temporary media.
No clinical image, PDF, WebSocket, capture, report, or mutation is in scope.

`GATE_0_STATUS = PASS`
