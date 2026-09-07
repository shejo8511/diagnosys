# Phase 8D build and audit results

## Frontend build

| Artifact | Phase 8C | Phase 8D | Delta |
| --- | ---: | ---: | ---: |
| transformed modules | 155 | 156 | +1 |
| `index.html` raw / gzip | 0.54 / 0.32 kB | 0.54 / 0.32 kB | unchanged |
| CSS raw / gzip | 8.94 / 2.38 kB | 9.59 / 2.50 kB | +0.65 / +0.12 kB |
| JavaScript raw / gzip | 345.11 / 106.10 kB | 348.23 / 106.99 kB | +3.12 / +0.89 kB |

Typecheck, lint and build pass. Package metadata and lock remain byte-identical
to Phase 8C. `npm audit` reports Critical 0, High 0 and total vulnerabilities
0. No viewer, modal, state, HTTP or UI framework was added.

## Dependency/runtime posture

- new frontend runtime dependencies: 0;
- new backend runtime dependencies: 0;
- `pip check`: PASS;
- Celery: absent;
- Redis: absent;
- Channels/Daphne: kept and covered by the full suite.

## Protected-state proof

Pre/post SHA-256 matches exactly for production PostgreSQL data/schema,
SQLite, package files and all nine protected migrations. The real-media
manifest remains 487 files with the same aggregate hash. The disposable test
database count after validation is zero.

| Protected artifact | Final SHA-256 / result |
| --- | --- |
| PostgreSQL data | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| PostgreSQL schema | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| real media / count | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 |
| protected migrations | 9/9 MATCH |

`DIAGNOSYSDB_DATA_WRITES = 0`

`DIAGNOSYSDB_SCHEMA_WRITES = 0`

`SQLITE_WRITES = 0`

`REAL_MEDIA_WRITES = 0`

`BUILD_AND_AUDIT_STATUS = PASS`
