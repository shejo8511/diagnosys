# Phase 8C build and security results

## Frontend build

| Artifact | Phase 8B | Phase 8C | Delta |
| --- | ---: | ---: | ---: |
| transformed modules | 153 | 155 | +2 |
| `index.html` raw / gzip | 0.54 / 0.32 kB | 0.54 / 0.32 kB | unchanged |
| CSS raw / gzip | 7.47 / 2.15 kB | 8.94 / 2.38 kB | +1.47 / +0.23 kB |
| JavaScript raw / gzip | 336.90 / 104.06 kB | 345.11 / 106.10 kB | +8.21 / +2.04 kB |

The modest first-write feature delta does not justify new lazy-loading or form
framework architecture. Package metadata and lock are byte-identical to Phase
8B. `npm audit` reports Critical 0, High 0 and total vulnerabilities 0.

## Backend/security regression

| Gate | Final result |
| --- | --- |
| Django check | PASS, 0 issues |
| migration drift | none |
| pip check | PASS |
| independent backend suite | 232 PASS |
| security gate | PASS: 52 characterization + 88 security + 13 hardening + 232 full |
| directed Patient write authority | 3 PASS: CSRF denial/success, reuse, foreign Company denial |
| WebSocket/Channels regression | PASS within full suite |
| accepted deploy warnings | only `security.W005`, `security.W021` |

Pre/post SHA-256 is identical for Patient API serializers/views/tests,
service, selectors and models. The central API/CSRF clients are unchanged;
Phase 8C only consumes them. There are no backend or frontend dependency
changes, Celery remains absent, Redis remains absent and Channels remains.

Production PostgreSQL data/schema, SQLite, and real-media fingerprints remain
`a8917b9c…`, `63fd64a9…`, `e438213…`, and `aea985d1…` with 487 files. The nine
protected migrations all match. Data, schema, SQLite and real-media writes are
therefore zero.

`KNOWN_SECURITY_FAILURES = 0`

`SECURITY_XFAIL = 0`

`BUILD_AND_SECURITY_STATUS = PASS`
