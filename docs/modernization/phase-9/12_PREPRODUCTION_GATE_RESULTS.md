# Phase 9 preproduction gate results

Final automated run completed on 2026-08-31 with the canonical Python 3.13.15
environment, isolated `pip-audit 2.10.1`, Node 24.20.0/npm 11.19.0 and the local
PostgreSQL test cluster at `localhost:5434`.

## Automated result

| Gate | Result |
| --- | --- |
| empty PostgreSQL migration | PASS; all migrations including `security_audit.0001_initial`, then disposable DB dropped |
| Phase 9 audit/rate/proxy-CSP tests | 28 PASS in 82.29 s |
| Django system check | PASS |
| migration drift | none |
| characterization | 52 PASS in 153.96 s |
| known-security matrix with `--runxfail` | 88 PASS in 498.40 s; known failures 0 |
| security hardening | 20 PASS in 25.86 s |
| complete backend suite | **279 PASS in 804.79 s** (baseline 244) |
| historical security gate | `DIAGNOSYS_SECURITY_GATE=PASS` |
| `pip check` | PASS, no broken requirements |
| isolated Python dependency audit | no known vulnerabilities; Critical 0, High 0 |
| frontend typecheck / lint | PASS / PASS |
| frontend tests | **90 PASS** in 24.29 s |
| frontend build | PASS; 157 modules; `/app/` asset base retained |
| npm audit | 0 vulnerabilities; Critical 0, High 0 |
| proxy/direct-media/CSP validation | 5 PASS within the Phase 9 set |
| protected migration hashes | 9/9 PASS |
| private key artifact scan in project tree | PASS; none found outside ignored environments/media |

The expected `makemigrations` warning that the disposable nominal test database
does not exist appears only after pytest has destroyed it; the command still
reported `No changes detected`. The fresh-migration stage independently created,
migrated, checked and dropped `test_diagnosys_phase9_fresh`.

`PREPRODUCTION_AUTOMATED_GATE = PASS`

## Data-safety comparison

| Protected artifact | Before | After | Writes |
| --- | --- | --- | --- |
| production PostgreSQL data | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` | same | 0 |
| production PostgreSQL schema | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` | same | 0 |
| `db.sqlite3` | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` | same | 0 |
| real media tree | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 files | same / 487 | 0 |
| Python exact lock | `894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29` | same | 0 |
| frontend package / lock | `57813b71...50a2733` / `8e32b36e...7c9100e` | same | 0 |

No `test_diagnosys_phase2` or `test_diagnosys_phase9_fresh` database remained
after the gate. Test media was process-owned temporary storage. No production
migration, real media operation, Git staging/commit or history rewrite occurred.

## Manual production actions (not automated PASS)

- rotate/revoke externally exposed or uncertain key/credential material and
  retain non-secret evidence;
- perform the coordinated Git-history remediation after rotation;
- provision a real TLS certificate/key in an external secret store;
- render a real hostname, allowed hosts and HTTPS CSRF origins;
- deploy/firewall the Nginx same-origin topology and verify private backends;
- decide HSTS preload/subdomain posture, audit retention/legal policy and the
  final capture request-size product value;
- tune/monitor initial rate policies using real sanitized load evidence.

`MANUAL_PRODUCTION_ACTION_REQUIRED = YES`
