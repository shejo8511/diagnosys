# Phase 7 pre-change baseline

Captured on 2026-08-30 before any Phase 7 API source, settings, test, or
requirement change.

## Repository identity and provenance

| Field | Value |
| --- | --- |
| Branch | `main` |
| HEAD | `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Porcelain status entries | 101 |
| Modified entries | 53 |
| Deleted entries | 19 |
| Untracked entries | 29 |
| Staged paths | 0 |

The worktree remains intentionally dirty from user work and completed,
uncommitted modernization phases. Phase 7 owns only its explicit path/hunk
inventory; it must not reinterpret the rest of the tree.

The 13 mixed-provenance paths from Phase 6 remain under manual-hunk review.
Phase 7 anticipates small changes only to `exam_core/settings.py` and
`exam_core/urls.py` from that list. All other mixed paths are outside the API
implementation unless a separately documented need appears.

No `git add`, commit, push, reset, restore, checkout, stash, clean, merge, or
rebase operation was performed.

## Verified Phase 6 checkpoint to reproduce

| Gate | Phase 6 baseline |
| --- | --- |
| Python / Django / PostgreSQL | 3.13.15 / 5.2.17 / 17.5 |
| Characterization | 52 passed |
| Security baseline | 88 passed, 0 xfailed |
| Security hardening | 13 passed |
| Architecture | 9 passed |
| Services/selectors | 19 passed |
| Full suite | 181 passed |
| Coverage | 79.26% (1357/1712) |
| Security gate | PASS |
| Critical / High advisories | 0 / 0 |
| Model/schema changes | 0 |
| Protected migrations | 9/9 unchanged |

## Phase 6 architecture source fingerprints

| Path | Pre-Phase-7 SHA-256 |
| --- | --- |
| `exam_core/settings.py` | `cd81153dd0236b8f1571aff34b3f213c052a3f147bd7e4dc428737aa7ad4aed9` |
| `exam_core/urls.py` | `0c9d8800a07816cfffa4c8584fdcd8232de2e5db3fcab02384e4e612f0982ea4` |
| `company/selectors.py` | `c12746494611364535f67d12ac2ddd3790550358faefb59d4bde88d55488d50f` |
| `company/services.py` | `d3749f8ab613ed73a4ea6d5de864628f08dba45cda8c7aa46709c1c2e50546ff` |
| `patient/selectors.py` | `f6910b26404731fa10d7d53335d94fe9d235af6045f82abdb9a6df27c2d3eba0` |
| `patient/services.py` | `e4a6cf82a9fe11da7f2e10389334eee95f5ec67542b95744d48c71853591dc8d` |
| `exam/selectors.py` | `d112735f6c74bb800ccfe9cf05f5332d86de034a3ad7ed5a702f81f0f03dc24a` |
| `exam/services/exams.py` | `4f0f3cb56625e31e2d15d32e7e32a538512a514a37b22a4ce26e21c31d43ec95` |
| `exam/services/samples.py` | `b47139394d625b0e138956ec90013f2dd52bf14592f89c546139250b18a4b8be` |
| `exam/services/capture.py` | `b267ef1f3bb7964a44df303db34d553378c4e906f507c9f855e1aaba9bd8242e` |
| `exam/services/reports.py` | `40f0ac5eb67e9f75a2a1c16faf87bf5b271729fa2bc65ab123fcfdbcd03e4cd8` |
| `tests/architecture/test_module_boundaries.py` | `00a33ce393da1de87edac28db9f4cd33f257b3ed812a53f0ce9e118cc3f35b27` |

## Data and file invariants

| Artifact | Pre-Phase-7 value |
| --- | --- |
| production PostgreSQL data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| production PostgreSQL schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| SQLite SHA-256 | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| media fingerprint / files | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 |

API tests must use the guarded local PostgreSQL test database and temporary
media. Production data/schema, SQLite and real clinical media remain read-only.

`GATE_0_STATUS = PASS`
