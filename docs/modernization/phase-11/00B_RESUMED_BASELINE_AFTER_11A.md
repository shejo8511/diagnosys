# Resumed Phase 11 baseline after Phase 11A

Captured 2026-09-05 before any resumed Phase 11 implementation changes.

`ORIGINAL_PHASE11_BASELINE = BLOCKED`

`PHASE11A = PASS`

`RESUMED_PHASE11_GATE1 = PASS`

The historical `00_PRE_CHANGE_BASELINE.md` remains unchanged. Its 282 PASS /
1 FAIL result is not relabeled. This additional baseline records a new,
independent execution after the authorized Phase 11A repair.

## Preservation and runtime

Branch `main`, HEAD `c45f19188b3b990dd2fb39a9387204199d6cf261`;
109 porcelain entries (53 modified, 19 deleted, 37 untracked); staged paths 0;
pre-existing tracked diff 72 files / +884 / −2107. No Git mutation occurred.
All 291 inventoried source files exactly matched the Phase 11A final inventory.
The historical report, eight Phase 11A documents, rate-limit tests, limiter,
models and audit migration have separate preserved fingerprints.

Observed Python 3.13.15, Django 5.2.17, DRF 3.18.0, Node 24.20.0,
npm 11.19.0, PostgreSQL server/client 17.11. No platform or dependency upgrade.
The verified temporary Node runtime is selected per command. Tests use
`exam_core.settings_test`, isolated PostgreSQL `test_diagnosys_phase2` on
`localhost:5434`, synthetic credentials and process-owned temporary media.
No runtime secret/environment file is loaded.

## Independent resumed Gate 1

Entry sequence: explicit `pytest tests/rate_limit/ -q`, followed by the
unchanged `scripts/preproduction_gate.sh`. The latter invokes the original
security gate, complete backend suite, checks, dependency audits and frontend
baseline in their existing order. Phase 11A PASS was not substituted for this
new run. The complete request, original Phase 11 instructions and required
Phase 9, Phase 10 and Phase 11A documents were read.

| Check | Resumed result |
| --- | --- |
| Explicit rate-limit suite | 30 PASS, 32.38 s |
| Fresh isolated PostgreSQL migration / check | PASS, including security audit; disposable DB removed |
| Audit / rate / deployment suites | 50 PASS, 50.21 s |
| Django system check | PASS |
| Migration drift, before and after full suite | No changes detected |
| Production deploy check | Only accepted W005 and W021 |
| Characterization | 52 PASS, 52.48 s |
| Strict security baseline | 88 PASS, 110.81 s; known failures 0 |
| Security hardening | 20 PASS, 10.88 s |
| Full backend | 305 PASS, 351.17 s; failures 0 |
| Security gate | DIAGNOSYS_SECURITY_GATE=PASS |
| pip check | PASS |
| Python dependency audit | No known vulnerabilities; Critical 0 / High 0 |
| Frontend typecheck / lint | PASS / PASS |
| Frontend tests | 146 PASS, 21 files, 21.09 s |
| Frontend build | PASS, 160 modules, `/app/` base |
| npm audit | 0 vulnerabilities; Critical 0 / High 0 |
| Original protected migrations | 9/9 hash checks PASS |
| Phase 9 security migration | Unchanged |
| Preproduction gate | PREPRODUCTION_AUTOMATED_GATE=PASS, exit 0 |

The nominal test database missing after pytest teardown produces the previously
documented migration-history warning, followed by `No changes detected`.
Fresh migration/check is independently verified at the start of the gate.

## Data fingerprints before and after this Gate 1

| Artifact | Matching SHA-256 |
| --- | --- |
| PostgreSQL normalized data | `de9efdae82c3662940261de011738ab4c6609add61e09c8ef384a0fe1dede544` |
| PostgreSQL normalized schema | `d26670d3b31e53a7872cea45e5d4961eb3d2710954b1c15ddc46b0a4c0dbe05e` |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Real media, 487 files | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` |
| Original Phase 11 failed report | `33263f0a6d1149e9b2657d01c9b2c45d57a96e66227822f05526a1324add23b5` |
| Production limiter | `c80d26e8356679599865522c25d9baea6fd19bb16aa17397efc46fb8a50f19f0` |
| Phase 9 security migration | `9e0f1924f4857a4f9e22e0874bcbf934a39aee9a0437e8f269d223772f771800` |

PostgreSQL reads used `default_transaction_read_only=on`. Dump streams were
hashed without saving/displaying contents, excluding only randomized
restrict/unrestrict control lines. No clinical image was inspected.
Production data/schema writes 0; SQLite writes 0; real-media writes 0.

Gate 2 is authorized only from this completed result. Fixed-wall-clock rate
semantics, Phase 11A clock fixtures, limits and 429 assertions remain protected.
External operations, clinical concurrency work and deployment remain outside
this execution's authority.
