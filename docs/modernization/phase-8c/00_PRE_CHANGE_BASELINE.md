# Phase 8C pre-change baseline

Captured on 2026-08-30 before any Phase 8C frontend source, route, test,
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

The dirty worktree contains user work and completed uncommitted modernization
phases. Phase 8C may touch only its explicit Patient Create frontend paths,
small routing/list/style/test changes, the Phase 8 strangler map, and
`docs/modernization/phase-8c/`. No unrelated path may be reset, restored,
cleaned, staged, committed, merged, or rebased.

## Verified checkpoint to reproduce

| Gate | Phase 8B result |
| --- | --- |
| Backend full / security gate | 232 PASS / PASS |
| Characterization / security / hardening | 52 / 88 / 13 PASS |
| Frontend typecheck / lint / tests / build | PASS / PASS / 46 PASS / PASS |
| npm Critical / High | 0 / 0 |
| Model/schema changes / migrations | 0 / 0 |
| Protected migrations | 9/9 unchanged |

Current React routes are `/app/`, `/app/patients`,
`/app/patients/:patientId`, `/app/exams`, and `/app/exams/:examId`. Patient
Create is legacy before this slice.

## Protected source fingerprints

| Path | Pre-Phase-8C SHA-256 |
| --- | --- |
| `patient/api/serializers.py` | `6307cab2df13450ab406e742028f49dc6445c6c320676521a369816883bedd37` |
| `patient/api/views.py` | `63aabfb9851dfb59eec325e01ee1e8666c1d69b769543ea9e1e9985523d9d5d5` |
| `patient/services.py` | `e4a6cf82a9fe11da7f2e10389334eee95f5ec67542b95744d48c71853591dc8d` |
| `patient/selectors.py` | `7548f74edae12b8ea620abf60cdf14d2330aaa8b039671e4827c18bd8dd3d5b3` |
| `patient/models.py` | `3e40a4e084a40665d6351fc2e11fdce99c1b5c8da8cf01fe36b433199e124952` |
| `tests/api/test_patient_api.py` | `fd796d7630be4521be1a674713250f7b24062b10ba7a97aa3db096be33f5440b` |
| `frontend/package.json` | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` |
| `frontend/package-lock.json` | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` |
| `frontend/src/features/patients/api.ts` | `ac187e4259e26398dcad75732eb302e3ac0bd9c0a764d78b0ab4465cb5cbba93` |
| `frontend/src/features/patients/hooks.ts` | `5cb28ec97508a73f3b04e76c9a075e13237d1ad06d244ab0ded2556eaac6ae5b` |
| `frontend/src/features/patients/types.ts` | `1f9769e66c6de3095d5896df21e179a8fe594c4f837b0ccaff166a6a89de1c2d` |
| `frontend/src/api/client.ts` | `c670a0d2a8821351c452e6100a731533ba4dbb7065f0e6eda533273e569e0615` |
| `frontend/src/api/csrf.ts` | `7278f7e8b99a4c083c09f5a042f752195be593af77aad48e44fae53dba24bff5` |
| Phase 8 strangler map | `0001c1f533fccdda3b69a2a43862789ddac3d5286160eeabac4a813c9eeecf0d` |

The 59 versionable Phase 8B frontend files have aggregate fingerprint
`fa259d1d613125eff75dd9bd0e5f2752b542ddd5422388090174a1bbfcbcafd1`.
Package metadata/lock must remain byte-identical because no dependency is
needed for Patient Create.

## Data, media, and schema invariants

| Artifact | Pre-Phase-8C value |
| --- | --- |
| PostgreSQL production data | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| PostgreSQL production schema | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Real media fingerprint / count | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 |

Frontend tests must use synthetic data and fetch stubs. Backend tests remain
confined to the guarded PostgreSQL test database and temporary media. All nine
protected migration hashes match the established inventory.

`GATE_0_STATUS = PASS`
