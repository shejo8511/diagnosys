# Phase 8 pre-change baseline

Captured on 2026-08-30 before any Phase 8 frontend/configuration change. The
Git repository root is `exam_core/`; its parent workspace is not a Git
worktree.

## Repository identity and provenance

| Field | Value |
| --- | --- |
| Branch | `main` |
| HEAD | `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Porcelain status entries | 106 |
| Modified entries | 53 |
| Deleted entries | 19 |
| Untracked entries | 34 |
| Staged paths | 0 |
| Tracked diff | 72 files changed, 772 insertions, 2108 deletions |

The worktree remains intentionally dirty from user work and completed,
uncommitted modernization phases. Phase 8 owns only its explicit frontend,
`.gitignore`, test, and documentation paths. It must preserve all unrelated
tracked and untracked work. No `git add`, commit, push, reset, restore,
checkout, stash, clean, merge, or rebase operation is authorized.

## Phase 7 checkpoint to reproduce

| Gate | Phase 7 baseline |
| --- | --- |
| Python / Django / DRF / PostgreSQL | 3.13.15 / 5.2.17 / 3.18.0 / 17.5 |
| Characterization / security / hardening | 52 / 88 / 13 passed |
| Architecture / services / API | 14 / 19 / 46 passed |
| Full suite | 232 passed |
| Coverage | 82.70% total; 95.58% API modules |
| Security gate | PASS |
| Critical / High advisories | 0 / 0 |
| Model/schema changes / migrations | 0 / 0 |
| Protected migrations | 9/9 present and unchanged |

## Contract source fingerprints

| Path | Pre-Phase-8 SHA-256 |
| --- | --- |
| `exam_core/settings.py` | `95467420f5cc8c99b67496020ac4057d6537e1eb41cf7b91a046aaf58bcc3525` |
| `exam_core/urls.py` | `1fbd5ffeeee1036f8e25503aba233515fb2f680d0c47f0300252f62cf088acba` |
| `diagnosys_api/urls.py` | `54465cfddf57fe6a2f65ae95d13ff332afd4a87d692b9fffd89cba2de3a3b55a` |
| `diagnosys_api/exceptions.py` | `078c48ea273836e26df4afde3c413b6716379df5ec2eb5ccae2738c843dac0ea` |
| `user/api/views.py` | `cf01a86f4cd933455409e80420b93d59f63b33d264ddbf4014ab9b6dc9de2b35` |
| `company/api/views.py` | `9d67c8ed204dbee2f604863b42e0cee866f4411c9ed5b439043751a28f28e3c8` |
| `patient/api/views.py` | `63aabfb9851dfb59eec325e01ee1e8666c1d69b769543ea9e1e9985523d9d5d5` |
| `patient/api/serializers.py` | `6307cab2df13450ab406e742028f49dc6445c6c320676521a369816883bedd37` |
| `.gitignore` | `b157cb81c6b2adc6ba3553363659e8d0f5ded03df5b9009325bab8c1341e4924` |

The API response shapes, authentication model, selectors, services, models,
migrations, Django templates, forms, and legacy URLs are not Phase 8 rewrite
targets. The intended React base is `/app/` on the Vite development origin;
no Django route is taken over and no production deployment is performed.

## Data and file invariants

| Artifact | Pre-Phase-8 value |
| --- | --- |
| production PostgreSQL data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| production PostgreSQL schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| SQLite SHA-256 | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| media fingerprint / file count | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 |

Frontend tests must use synthetic fixtures and fetch stubs. Backend tests must
continue using the guarded disposable PostgreSQL test database and temporary
media. Production PostgreSQL, SQLite, and real clinical media remain read-only.

`GATE_0_STATUS = PASS`
