# Phase 8E pre-change baseline

Captured on 2026-08-30 before any Phase 8E backend, frontend, test, style,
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

The dirty worktree contains user work and completed, uncommitted modernization
phases through Phase 8D. Phase 8E may touch only the authorized report-file
response headers/tests, existing Exam frontend modules, the Phase 8 strangler
map, and `docs/modernization/phase-8e/`. No unrelated path may be reset,
restored, cleaned, staged, committed, merged, or rebased.

## Required source review

The Phase 7 API/security/catalog contracts, Phase 8 frontend security,
architecture and client contracts, Phase 8B Exam Detail migration, and Phase
8D clinical media contract/architecture/CSP/cache/handoff/manifest were read
before implementation. They require an authenticated domain-resource GET,
the centralized binary client, explicit demand, short-lived Blob state and no
report generation.

## Verified pre-change gates

| Gate | Result |
| --- | --- |
| Python / Django check | 3.13.15 / PASS, 0 issues |
| migration drift | none |
| backend independent suite | 237 PASS in 352.01 s |
| security gate | PASS: 52 characterization + 88 security + 13 hardening + 237 full |
| known security failures / XFAIL | 0 / 0 |
| pip check | PASS |
| Node / npm | 24.20.0 / 11.19.0 |
| frontend typecheck / lint | PASS / PASS |
| frontend tests | 77 PASS |
| frontend build | PASS, 156 modules |
| npm audit Critical / High / total | 0 / 0 / 0 |

The isolated test target was `test_diagnosys_phase2` on PostgreSQL
`localhost:5434`; it was removed after every test cycle. Test settings rebased
report/media files to a process-owned temporary directory. The expected
dry-run warning about an absent disposable database does not affect the
`No changes detected` result.

## Relevant pre-change fingerprints

| Path | SHA-256 |
| --- | --- |
| `exam/api/views.py` | `3a53909df81cd0cf23970ddf9e250d3826c45737ea5c3213ee99fa5a66321596` |
| `exam/api/urls.py` | `68e2d95cbe7cae3e4d7e745db3f5f1ba56d0006950a9dd9334aa93c7803ed0dd` |
| `exam/services/reports.py` | `40f0ac5eb67e9f75a2a1c16faf87bf5b271729fa2bc65ab123fcfdbcd03e4cd8` |
| `exam/reporting.py` | `f5bc24eee708e94aa42215c316570d1926fec47dc638f03e485c61e8cb270279` |
| `exam/selectors.py` | `d112735f6c74bb800ccfe9cf05f5332d86de034a3ad7ed5a702f81f0f03dc24a` |
| `tests/api/test_reporting_api.py` | `040c910a2075c838356bce480d3a179c453b1bdd47f0704ae201572ccd9f396e` |
| `frontend/src/api/client.ts` | `ca1b60bf803e079eacb64970fa2968826efefe9978618b72239137faaf3714d0` |
| `frontend/src/features/exams/api.ts` | `f7e7b90c62518c7e58b174d8f3745371e10c8022b40d054da8c8e4dfeba7b385` |
| `frontend/src/features/exams/hooks.ts` | `236d62b3188441ef19fb33ec8bffbd89d167e4725c51e385a45ca6390d6120f8` |
| `frontend/src/features/exams/ExamDetailPage.tsx` | `6d4140621620431e334b5535c22672f5f6d7787a7dc5ba9483ea9b56b754c267` |
| `frontend/src/features/exams/SampleImageViewer.tsx` | `ee3aa87b5d507173de679413dabe7d2b37be5d242cb9ebf57a915270adc08a4e` |
| `frontend/package.json` | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` |
| `frontend/package-lock.json` | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` |
| Phase 8 strangler map | `a8309532d94248ea79409fb6d2779a195a18c3f7c65a86b41ba20aed9fb7b9a2` |

Package metadata and lock must remain byte-identical: Phase 8E needs no new
frontend or backend runtime dependency. Phase 8D has 64 versionable frontend
files before this slice.

## Data, report, media, and schema invariants

| Artifact | Pre-Phase-8E value |
| --- | --- |
| PostgreSQL production data | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| PostgreSQL production schema | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Real media fingerprint / count | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 |
| Protected migration hashes | 9/9 match the established inventory |

A read-only production query found 163 Exams, 70 with report references, and
all 70 report references use a `.pdf` suffix. Frontend tests must use synthetic
PDF Blobs; backend tests must use the disposable database and temporary files.

`GATE_0_STATUS = PASS`
