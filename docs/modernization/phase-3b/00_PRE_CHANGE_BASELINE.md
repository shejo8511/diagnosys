# Phase 3B pre-change baseline

Captured before Phase 3B functional or security code changes.

## Git identity

- Branch: `main`
- HEAD: `c45f19188b3b990dd2fb39a9387204199d6cf261`
- Staged paths: `0`
- Tracked status entries: `57`
- Modified tracked paths: `39`
- Deleted tracked paths: `18`
- Untracked status entries: `19`
- Diff summary: `57 files changed, 431 insertions, 1432 deletions`

## Existing worktree state

The dirty worktree is the preserved result of the audit and Phases 1 through
3A. It includes the Phase 3A authorization changes in
`company/authorization.py`, `company/views.py`, and the security tests. It also
includes the previously documented settings, migration, patient/exam,
templates, dependency, SQLite, bytecode, static, and clinical-media status.
No pre-existing path was staged, reset, restored, cleaned, or removed.

Clinical media paths and identifiers are intentionally omitted from this
document. There were 20 pre-existing media status entries.

## Protected-target fingerprints

| Target | Pre-change SHA-256 / aggregate |
| --- | --- |
| `diagnosysdb` data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| `diagnosysdb` schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| real media manifest | `3f8a7d13f9c2bee4cd419a6ad15723ccad7345b8c6ecd959302c2d550035ca4f` |
| main aggregate | 8 users, 8 companies, 39 patients, 163 exams, 4336 samples, 72 migrations |

The PostgreSQL fingerprints were recomputed through read-only dump/catalog
operations. The SQLite fingerprint and main aggregate match the Phase 3A
handoff exactly. No disposable PostgreSQL test database existed at capture.

## Phase 3B target fingerprints

| Path | Pre-change SHA-256 |
| --- | --- |
| `company/authorization.py` | `4f5e9f822ac98dfb098c9dde7a189382eb74f3755c95e7c70c7d42d45845cbc5` |
| `company/views.py` | `80b34f14942c1a26a2500fc5ed6b42ca4ad8e4782576b008b128fdbf19640046` |
| `patient/views.py` | `e644da1126201f9d21cf2a51dd035faa6c81ad2854f51e5e978e128cb3d20fc7` |
| `patient/urls.py` | `a014115484ac394e8cb27f48a163fe66e95563c4598ab69299047858b9d2d755` |
| `patient/models.py` | `3e40a4e084a40665d6351fc2e11fdce99c1b5c8da8cf01fe36b433199e124952` |
| `patient/forms.py` | `9293386e5287db17e8b545e1bf2e6facfbbded526de60c1bf601f1a3d87b9934` |
| `exam/views.py` | `4803bdb62cd67ef0a2aaaf0b3e1014ba3d486c64520b3d118f4cad1e7db1dc9c` |
| `exam/urls.py` | `29f1f6f2eb4730f09fb25d23a48f5dfb0e32077a0d8d2b4f0248b7c62de323db` |
| `exam/models.py` | `d4ee80870bf07b2e6320c7a498c110a4b0560d8a358949ba4a678c4e2b0d5e40` |
| `exam/forms.py` | `a30805a942013d7c2199c1147294db6af54001fe740cbeb1a491fff7048f794d` |
| `tests/security_baseline/test_authorization.py` | `5565b6e8ec19b012321ac418839e272f63bfec13be2611281d79ec676d4b802c` |
| `tests/security_baseline/test_pdf_media.py` | `c739499aeafab342d32e4124072cfb7bc1c5f072c0bcc7ced3de01f373615586` |

No secret, password, patient identity, report name, or clinical path is recorded.
