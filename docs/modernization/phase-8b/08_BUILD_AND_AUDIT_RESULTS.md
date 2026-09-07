# Phase 8B build, audit, and regression results

## Frontend production build

| Artifact | Phase 8 | Phase 8B | Change |
| --- | ---: | ---: | ---: |
| transformed modules | 146 | 153 | +7 |
| `index.html` | 0.54 kB / 0.32 kB gzip | 0.54 kB / 0.32 kB gzip | unchanged |
| CSS | 5.07 kB / 1.70 kB gzip | 7.47 kB / 2.15 kB gzip | +2.40 / +0.45 kB |
| JavaScript | 327.68 kB / 102.58 kB gzip | 336.90 kB / 104.06 kB gzip | +9.22 / +1.48 kB |

`npm run build` passed. The modest read-only feature increase does not justify
introducing route code-splitting architecture in this slice.

`npm audit` reports 0 Critical, High, Moderate, Low, Info, and total
vulnerabilities across 258 dependencies. `package.json` and
`package-lock.json` remain byte-identical to Phase 8; new dependencies are 0.

## Backend and invariant regression

| Gate | Final result |
| --- | --- |
| Django check | PASS, 0 issues |
| migration drift | none |
| pip check | PASS |
| independent full suite | 232 PASS |
| security gate | PASS: 52 + 88 + 13 + 232 |
| WebSocket regression | PASS within backend suite |
| protected migrations | 9/9 SHA-256 match |

Production PostgreSQL data/schema, SQLite, and real media fingerprints remain
respectively `a8917b9c…`, `63fd64a9…`, `e438213…`, and `aea985d1…` with 487
media files: all exact matches to the pre-change baseline. Therefore data,
schema, SQLite, and real-media writes are all zero.

`BUILD_AND_AUDIT_STATUS = PASS`
