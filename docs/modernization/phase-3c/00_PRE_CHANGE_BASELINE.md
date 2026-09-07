# Phase 3C pre-change baseline

Captured before Phase 3C functional or security code changes.

## Git identity

- Branch: `main`
- HEAD: `c45f19188b3b990dd2fb39a9387204199d6cf261`
- Staged paths: `0`
- Non-media modified status entries: `35`
- Non-media deleted status entries: `2`
- Non-media untracked status entries: `20`
- Pre-existing media status entries: `20`
- Diff summary: `57 files changed, 592 insertions, 1533 deletions`

The dirty worktree is the preserved result of the audit and Phases 1 through
3B. It includes the documented authorization, isolated test harness,
migration, settings, template, legacy artifact, bytecode, static, and clinical
media status. No existing path was staged, reset, restored, cleaned, stashed,
or removed. Clinical paths and identifiers are deliberately omitted.

## Protected targets

| Target | Pre-change SHA-256 / aggregate |
| --- | --- |
| `diagnosysdb` data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| `diagnosysdb` schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| independent real-media content manifest | `cd8a19b0ad6abfcb98e2e3e11755d55cc15cc8ffc68bbd53de7c6a8f248412a4` |
| Phase 1–3 canonical real-media manifest | `3f8a7d13f9c2bee4cd419a6ad15723ccad7345b8c6ecd959302c2d550035ca4f` |
| main aggregate | 8 users, 8 companies, 39 patients, 163 exams, 4336 samples, 72 migrations |

The dump/catalog operations were read-only. No disposable PostgreSQL test
database existed at capture.

## Starting test state

- Characterization expected: 51 passed, 0 failed.
- Security expected: 47 passed, 13 xfailed.
- Strict expected: 47 passed, 13 reproduced failures.
- Phase 3B full suite: 98 passed, 13 xfailed.
- Phase 3B total coverage: 73.97%.

No secret, password, patient identity, report name, clinical path, or clinical
file metadata is recorded in this document.
