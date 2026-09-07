# Phase 3D security gate results

## Final gate execution

`scripts/security_gate.sh` completed with
`DIAGNOSYS_SECURITY_GATE=PASS` against the exact isolated PostgreSQL database
contract (`test_diagnosys_phase2` on `localhost:5434`) and a temporary media
root. All credentials used by the run were synthetic/local test values.

| Gate | Result |
| --- | --- |
| Normal Django system check | 0 issues |
| Django deployment check | Exit 0; exactly `security.W005` and `security.W021` |
| Unexpected deploy warnings | 0 |
| `pip check` | No broken requirements |
| Characterization suite | 51 passed, 0 failed |
| Security baseline with strict known-failure execution | 88 passed, 0 failed, 0 xfailed |
| Phase 3D hardening suite | 12 passed, 0 failed |
| Complete suite | 151 passed, 0 failed, 0 xfailed |
| Migration drift | 0; `No changes detected` |
| Protected migration hashes | 9/9 present and identical to the Phase 1C/2 inventory |

The test suites emitted only the carried Python import-loader and Channels
`cgi` deprecation warnings. The migration drift command emitted the expected
runtime warning that the disposable database had already been destroyed; it
still returned exit zero and reported no changes.

## Gate correction discovered during execution

An initial run used an otherwise safe disposable name accepted by the first
script draft, while a characterization assertion requires exactly
`test_diagnosys_phase2`. That run stopped at 50/51 characterization tests. The
script precondition was tightened to the existing exact contract, the temporary
database was confirmed absent, and the complete gate was rerun successfully.
No application assertion or security control was weakened.

## Protected-target integrity

| Target | Final evidence | Result |
| --- | --- | --- |
| `diagnosysdb` data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` | unchanged / 0 writes |
| `diagnosysdb` schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` | unchanged / 0 writes |
| Main aggregate | 8 users, 8 companies, 39 patients, 163 exams, 4336 samples, 72 migrations | unchanged |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` | unchanged / 0 writes |
| Real media manifest | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` across 487 files | unchanged / 0 Phase 3D writes |
| Disposable PostgreSQL databases after teardown | 0 | clean |
| Staged paths | 0 | clean |

The 20 media Git status entries are the same pre-existing modified/deleted
entries recorded before Phase 3D. Tests never used real media or the runtime
database.

## Coverage

Coverage was measured across `user`, `company`, `patient` and `exam` during a
separate complete 151-test run. Statement counts legitimately decreased after
removing active diagnostic output; no test was added merely to inflate the
metric.

| Scope | Phase 3C | Phase 3D | Result |
| --- | ---: | ---: | --- |
| Total | 76.06% (1239/1629) | 78.39% (1201/1532) | no regression |
| User | 51.54% (117/227) | 59.09% (117/198) | increased |
| Company | 87.29% (419/480) | 88.21% (419/475) | increased |
| Patient | 88.70% (267/301) | 89.66% (260/290) | increased after diagnostic-output removal |
| Exam | 70.21% (436/621) | 71.18% (405/569) | increased after diagnostic-output removal |

## Scope verification

- Models changed in Phase 3D: 0.
- Migrations created in Phase 3D: 0.
- Dependency upgrades in Phase 3D: 0.
- Business/clinical workflow redesign in Phase 3D: 0.
- Active scoped diagnostic `print()` calls after remediation: 0.
- Security regressions or known failures: 0.
