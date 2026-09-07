# Phase 10 pre-change baseline

Captured 2026-09-05 before application edits. The Git root is `exam_core/`.

| Field | Evidence |
| --- | --- |
| Branch / HEAD | `main` / `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Porcelain entries | 109: 53 modified, 19 deleted, 37 untracked |
| Staged paths | 0 |
| Tracked diff | 72 files, 884 insertions, 2107 deletions |
| Python | 3.13.15 in `.venv-phase5-verify` |
| PostgreSQL server and dump client | 17.11 (Homebrew); local environment has advanced from the recorded Phase 9 17.5 baseline |
| Node | 24.20.0, official Darwin x64 archive rehydrated in a temporary directory and SHA-256 verified |
| Expected backend / frontend | 279 / 90 passing tests |

The worktree includes uncommitted prior modernization and user changes. No Git
staging, commit, restoration, cleanup or history operation is authorized.

The default shell exposed Node 22, so validation used the exact Phase 9 Node
baseline explicitly, without changing the system installation or shell profile:
`/tmp/diagnosys-phase10-node.K1J6kN/node-v24.20.0-darwin-x64/bin` was prepended
to PATH for each npm/gate command. This temporary runtime can be removed by OS
cleanup; future verification must reselect/recreate Node 24.20.0. The Python
entry point remains `.venv-phase5-verify/bin/python`, and the existing separate
audit environment supplies pip-audit. No local database password is recorded.

The required Phase 7 authentication/catalog, Phase 8 architecture/security/CSRF
and Phase 9 audit, rate-limit, CSP, production contract, results and handoff
documents were read. Phase 10 owns the React session feature, central session
boundary behavior, relevant regression tests and its documentation. Existing
clinical mutation, schema, legacy templates and operational production decisions
remain outside the slice.

## Protected baseline fingerprints

| Artifact | SHA-256 |
| --- | --- |
| Production data, normalized dump | `de9efdae82c3662940261de011738ab4c6609add61e09c8ef384a0fe1dede544` |
| Production schema, normalized dump | `d26670d3b31e53a7872cea45e5d4961eb3d2710954b1c15ddc46b0a4c0dbe05e` |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Media tree, 487 files | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` |
| Python exact lock | `894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29` |
| Frontend package | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` |
| Frontend lock | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` |
| Phase 9 models | `65928184dfc92e058929a650182688e7ccd1a3bf06e6a8073ae7b5c93a4d1089` |
| Phase 9 migration | `9e0f1924f4857a4f9e22e0874bcbf934a39aee9a0437e8f269d223772f771800` |

PostgreSQL 17.11 emits a random `\restrict`/`\unrestrict` dump token, so raw
dump hashes vary without data writes. The Phase 10 comparison removes only
these two control lines from `pg_dump --data-only/--schema-only --no-owner
--no-privileges` before hashing. Two consecutive normalized captures matched.
No dump contents or clinical paths are saved in this report.

The preproduction gate is the baseline entry point. It executes the existing
security gate, complete backend suite, checks, fresh isolated migration,
dependency audits and complete frontend validation. The completed baseline is:

| Check | Result |
| --- | --- |
| Fresh isolated migration / checks | PASS |
| Phase 9 directed tests | 28 PASS in 26.57 s |
| Characterization | 52 PASS in 50.07 s |
| Strict security baseline | 88 PASS in 106.85 s |
| Hardening | 20 PASS in 12.57 s |
| Full backend | 279 PASS in 280.98 s |
| Security gate / preproduction gate | PASS / PASS |
| Migration drift / pip check | None / PASS |
| Python audit | No known vulnerabilities |
| Frontend typecheck / lint | PASS / PASS |
| Frontend tests | 90 PASS, 16 files, 16.37 s |
| Build | 157 modules; JS 350.86 kB (gzip 107.36), CSS 10.27 kB (gzip 2.57) |
| npm audit | 0 vulnerabilities |

`PRE_CHANGE_BASELINE = PASS`. Application edits began only after completion.
