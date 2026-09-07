# Phase 8D pre-change baseline

Captured on 2026-08-30 before any Phase 8D backend, frontend, test, style,
strangler-map, or package change.

## Repository identity and provenance

| Field | Value |
| --- | --- |
| Branch | `main` |
| HEAD | `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Default porcelain entries | 107 |
| Modified / deleted / untracked | 53 / 19 / 35 |
| Staged paths | 0 |
| Tracked diff | 72 files, 772 insertions, 2108 deletions |

The dirty worktree contains user work and all completed, uncommitted
modernization phases. Phase 8D may touch only the authorized clinical-media
endpoint headers/tests, the existing Exam frontend slice, the Phase 8
strangler map, and `docs/modernization/phase-8d/`. No unrelated path may be
reset, restored, cleaned, staged, committed, merged, or rebased.

## Required source review

The Phase 7 API contract, exposure/security matrices and endpoint catalog;
the Phase 8 security, architecture and client contracts; the Phase 8B Exam
contract/architecture/migration record; and the Phase 8C handoff were read in
full before implementation. They agree that media bytes are available only
through domain resource identifiers and that `sample_url` remains internal.

## Verified pre-change gates

| Gate | Result |
| --- | --- |
| Python / Django check | 3.13.15 / PASS, 0 issues |
| migration drift | none |
| backend full suite | 232 PASS in 259.55 s |
| security gate | PASS: 52 characterization + 88 security + 13 hardening + 232 full |
| known security failures / XFAIL | 0 / 0 |
| pip check | PASS |
| Node / npm | 24.20.0 / 11.19.0 |
| frontend typecheck / lint | PASS / PASS |
| frontend tests | 62 PASS |
| frontend build | PASS, 155 modules |
| npm audit Critical / High / total | 0 / 0 / 0 |

The isolated test target was `test_diagnosys_phase2` on PostgreSQL
`localhost:5434`; it was absent before creation and removed by each test run.
Test settings rebased media to a process-owned temporary directory. The
expected dry-run warning about the absent disposable database does not affect
the `No changes detected` result.

## Relevant pre-change fingerprints

| Path | SHA-256 |
| --- | --- |
| `exam/api/views.py` | `c124adf5d80c3416be12b5304c997fc3f64a6d258f186b58da39d96dcf4c67a8` |
| `exam/api/urls.py` | `68e2d95cbe7cae3e4d7e745db3f5f1ba56d0006950a9dd9334aa93c7803ed0dd` |
| `exam/api/serializers.py` | `8d0ccdb4bb5b6543a8a93f09a4df018c3817f95f9525f2eb1de801bbff3955ad` |
| `exam/selectors.py` | `d112735f6c74bb800ccfe9cf05f5332d86de034a3ad7ed5a702f81f0f03dc24a` |
| `frontend/src/api/client.ts` | `c670a0d2a8821351c452e6100a731533ba4dbb7065f0e6eda533273e569e0615` |
| `frontend/src/features/exams/api.ts` | `88793cf9e0dc03c43f19e5ac382d18f0ad6a88167b85419e73763a2c5100a218` |
| `frontend/src/features/exams/hooks.ts` | `7d9842945df8dc106d2d7987ff8483916772b052041dd72626fc2c1813084ee9` |
| `frontend/src/features/exams/ExamDetailPage.tsx` | `2496a3b2dd69f5f77b7bc56af8c23e69b2c01f523455be60cf75e072f867ec12` |
| `frontend/package.json` | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` |
| `frontend/package-lock.json` | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` |
| Phase 8 strangler map | `4f3f104dca44ac75b292c72ef0d1de70c7948de5564b3bafffd3e98d8c320b6e` |

Package metadata and lock must remain byte-identical: Phase 8D needs no new
frontend or backend runtime dependency.

## Data, media, and schema invariants

| Artifact | Pre-Phase-8D value |
| --- | --- |
| PostgreSQL production data | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| PostgreSQL production schema | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Real media fingerprint / count | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 |
| Protected migration hashes | 9/9 match the established Phase 5 inventory |

The production database reports 4,336 Sample storage references, all with a
`.jpg` suffix. The capture service always persists JPEG. Frontend tests must
use synthetic mocked bytes; backend tests must use temporary media only.

`GATE_0_STATUS = PASS`
