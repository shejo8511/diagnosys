# Phase 8 build and security results

## Platform and build

| Gate | Result |
| --- | --- |
| Node / npm | 24.20.0 LTS / 11.19.0 |
| lock install | 234 total packages, exact lock |
| TypeScript strict | PASS |
| ESLint flat config | PASS, zero warnings |
| Vitest | 31/31 PASS |
| Vite build | PASS, 146 modules |

| Production artifact | Raw | gzip |
| --- | ---: | ---: |
| `index.html` | 0.54 kB | 0.32 kB |
| CSS | 5.07 kB | 1.70 kB |
| JavaScript | 327.68 kB | 102.58 kB |

`dist/` is ignored and not a versioned/deployed artifact. No premature chunk
optimization was applied.

## Dependency security

Definitive `npm audit` severities:

| Critical | High | Moderate | Low | Info |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 0 | 0 |

No forced audit fix was used. `pip check` reports no broken backend
requirements; no backend package or lock changed. `django-cors-headers` is not
installed in the Phase 5 verification runtime or declared by the current
runtime requirements. Its appearance in an historical `baseline.lock.txt`
does not install/enable it.

## Static security evidence

- raw production `fetch`: one occurrence, central client only;
- `dangerouslySetInnerHTML`: zero production occurrences;
- `console.log` / `console.debug`: zero;
- `localStorage` / `sessionStorage`: zero production occurrences;
- `any`, `@ts-ignore`, `@ts-expect-error`: zero;
- backend host in `src/`: zero;
- Axios/state/UI/CORS/compiler dependencies: zero;
- `/api/v1` base, same-origin credentials and CSRF behavior have direct tests.

## Backend/data safety

| Invariant | Final | Result |
| --- | --- | --- |
| PostgreSQL data dump | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` | unchanged |
| PostgreSQL schema dump | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` | unchanged |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` | unchanged |
| media | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3`, 487 files | unchanged |
| disposable test databases | 0 remaining | PASS |
| protected migrations | 9/9 SHA-256 match | PASS |

`DIAGNOSYSDB_DATA_WRITES = 0`

`DIAGNOSYSDB_SCHEMA_WRITES = 0`

`SQLITE_WRITES = 0`

`REAL_MEDIA_WRITES = 0`

`BUILD_AND_SECURITY_STATUS = PASS`
