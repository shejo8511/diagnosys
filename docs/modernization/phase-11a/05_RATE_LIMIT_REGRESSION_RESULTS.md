# Phase 11A regression results

`PHASE_11A_STATUS = PASS`

Completed 2026-09-05. The original gate order passed in one post-repair run;
no failing assertion was retried or bypassed.

## Targeted validation

| Command / check | Result |
| --- | --- |
| Pre-repair `pytest tests/rate_limit/test_clock_boundaries.py -q` | 20 PASS, 23.66 s |
| Repaired `pytest tests/rate_limit/ -q` | 30 PASS, 29.79 s |
| Explicit `pytest tests/rate_limit/test_endpoint_limits.py -q` | 4 PASS, 9.78 s |
| `pytest tests/audit/ tests/security_hardening/ -q` | 35 PASS, 25.48 s |
| Rate-limit suite, deliberately reversed collection | 30 PASS, 29.65 s |

The reversed run uses a temporary in-memory pytest plugin with
`pytest_collection_modifyitems(trylast=True)` and `items.reverse()`. It changes
only collection order, not expectations or retry behavior; no plugin/dependency
is installed. Both normal and reversed orders are planned validations, not
reruns seeking a green result after failure.

## Original preproduction sequence

`scripts/preproduction_gate.sh` is run unchanged with Python 3.13.15 / Django
5.2.17, Node 24.20.0 / npm 11.19.0, and isolated local PostgreSQL 17.11.
This executes the actual existing gate sequence, including
`scripts/security_gate.sh` and its complete `pytest tests/ -q`; those checks
are not replaced by focused tests or omitted as redundant.

Synthetic test environment: `DJANGO_SETTINGS_MODULE=exam_core.settings_test`,
`TEST_DB_NAME=test_diagnosys_phase2`, `TEST_DB_HOST=localhost`,
`TEST_DB_PORT=5434`, and synthetic-only test password/key. The existing local
test role is used. No runtime environment/secret file is loaded. Node is selected
per command from the verified temporary runtime; no shell profile is modified.

| Nested gate step | Result |
| --- | --- |
| Fresh isolated PostgreSQL migration and check | PASS, including `security_audit.0001_initial` |
| Audit / rate / deployment tests | 50 PASS, 46.11 s |
| Django check and pre-suite migration drift | PASS / No changes detected |
| Production check / deploy warnings | PASS, only previously accepted W005 and W021 |
| `pip check` | PASS |
| Characterization | 52 PASS, 47.58 s |
| Strict security baseline | 88 PASS, 110.39 s; known security failures 0 |
| Security hardening | 20 PASS, 9.09 s |
| Complete backend regression | 305 PASS, 370.41 s; 0 FAIL |
| Post-suite migration drift | No changes detected |
| Security gate | `DIAGNOSYS_SECURITY_GATE=PASS` |
| Python dependency audit | No known vulnerabilities; Critical 0 / High 0 |
| Frontend typecheck / lint | PASS / PASS |
| Frontend tests | 146 PASS, 21 files, 22.01 s |
| Frontend production build | PASS, 160 modules, `/app/` base retained |
| npm audit | 0 vulnerabilities; Critical 0 / High 0 |
| Original nine protected migration hashes | 9/9 PASS |
| Preproduction automated gate | `PREPRODUCTION_AUTOMATED_GATE=PASS`, exit code 0 |

The migration-drift command reports the existing warning that the nominal test
database no longer exists after pytest teardown, followed by `No changes
detected`. It does not indicate schema drift. Fresh migration/check was tested
independently at the beginning of the gate. No test database named
`test_diagnosys_phase2` or `test_diagnosys_phase9_fresh` remained afterward.

The frontend build produced the same asset names as the preceding baseline:
`index--4nObbH7.css` (11.18 kB / gzip 2.77) and `index-uG0OGCLN.js`
(359.93 kB / gzip 109.78). Build output remains ignored and unversioned.

The gate's existing external-action reminder is unchanged. Automated PASS does
not claim that external rotation, TLS/domain inputs, Git-history remediation,
HSTS, audit retention or capture-size product decisions are complete.

## Safety and change scope

The source inventory shows only two changed existing files:
`tests/rate_limit/test_endpoint_limits.py` and
`tests/rate_limit/test_rate_limit.py`. Two new test files provide the scoped
clock fixture and deterministic regressions. Production limiter, callers,
settings, models, migrations, runtime dependencies and frontend sources are
unchanged. Before/after data fingerprints and final gate results must match
before Phase 11A is declared PASS; that comparison is now complete and matched.

## Final protected-artifact comparison

| Artifact | Result / matching SHA-256 |
| --- | --- |
| `diagnosysdb` normalized data | `de9efdae82c3662940261de011738ab4c6609add61e09c8ef384a0fe1dede544` |
| `diagnosysdb` normalized schema | `d26670d3b31e53a7872cea45e5d4961eb3d2710954b1c15ddc46b0a4c0dbe05e` |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Real media, 487 files | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` |
| `requirements.txt` | `7f0ede8f86de273980eb9064381dde9d2d9fd5f73b818b02325d1f017a4cbce3` |
| Python lock | `894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29` |
| Frontend package | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` |
| Frontend lock | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` |
| Production limiter | `c80d26e8356679599865522c25d9baea6fd19bb16aa17397efc46fb8a50f19f0` |
| Audit/rate models | `65928184dfc92e058929a650182688e7ccd1a3bf06e6a8073ae7b5c93a4d1089` |
| Phase 9 security migration | `9e0f1924f4857a4f9e22e0874bcbf934a39aee9a0437e8f269d223772f771800` |
| Test settings | `f7599ca83b653add980c4e559a4aff3e9560a2b9e6c00ce601968e9b062924b1` |
| Base settings | `313bd2600254054cb0cd46dc8a2ebbf0f8b444af2bf6df7ce971c23284c850bd` |
| Original Phase 11 failure report | `33263f0a6d1149e9b2657d01c9b2c45d57a96e66227822f05526a1324add23b5` |

Final source inventory: 291 files, unchanged throughout the gate. Compared with
the 289-file pre-repair inventory, exactly the two existing test files changed
and the two test files were added. Original protected migrations remain 9/9;
Phase 9 security migration unchanged; new migrations 0; new runtime/test
dependencies 0; production PostgreSQL data/schema writes 0; SQLite writes 0;
real-media writes 0. Synthetic test database writes and temporary media are
isolated from those protected artifacts.

Git HEAD, empty index and pre-existing tracked diff remain unchanged. No
automatic commit, production action or Phase 11 continuation occurred.
