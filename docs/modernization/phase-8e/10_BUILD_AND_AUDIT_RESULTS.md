# Phase 8E build, audit and integrity results

## Frontend build and dependencies

| Gate | Result |
| --- | --- |
| Vite build | PASS, 157 modules |
| HTML | 0.54 kB; 0.33 kB gzip |
| CSS | 10.27 kB; 2.57 kB gzip |
| JavaScript | 350.86 kB; 107.36 kB gzip |
| npm audit Critical / High / total | 0 / 0 / 0 |
| package manifest / lock changed | NO / NO |
| new frontend/backend runtime dependencies | 0 / 0 |

The native iframe strategy adds no PDF rendering dependency. Compared with
Gate 0, the production build changes from 156 to 157 transformed modules;
JavaScript grows by 2.63 kB raw and 0.37 kB Vite-reported gzip, while CSS grows
by 0.68 kB raw and 0.07 kB gzip.

## Read-only integrity

| Artifact | Final SHA-256 / count | Result |
| --- | --- | --- |
| PostgreSQL production data | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` | MATCH |
| PostgreSQL production schema | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` | MATCH |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` | MATCH |
| real media | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 | MATCH |
| protected migrations | 9/9 | MATCH |
| `frontend/package.json` | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` | MATCH |
| `frontend/package-lock.json` | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` | MATCH |

Production data writes, schema writes, SQLite writes and real-media writes are
all zero. No model or migration changed. PostgreSQL-only enforcement, absence
of Celery/Redis and retained Channels behavior are unchanged.

`BUILD_AND_AUDIT_STATUS = PASS`
