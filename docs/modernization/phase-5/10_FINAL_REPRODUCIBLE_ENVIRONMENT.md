# Phase 5 final reproducible environment

## Canonical platform

| Component | Exact result |
| --- | --- |
| Standard CPython | 3.13.15 |
| Django | 5.2.17 LTS |
| PostgreSQL server | 17.5 (unchanged) |
| Channels / Daphne | 4.3.2 / 4.2.3 |
| xhtml2pdf / ReportLab / Pillow | 0.2.17 / 4.4.10 / 12.3.0 |
| DRF / Gunicorn | 3.18.0 / 26.2.0 |
| psycopg2-binary / pytz | 2.9.12 / 2026.3.post1 |
| pytest / pytest-django / pytest-cov | 9.1.1 / 4.14.0 / 7.1.0 |
| Celery / Redis / channels-redis | ABSENT / ABSENT / ABSENT |

The platform remains a Django modularity-preparation baseline, not an API,
frontend, queue, database, or deployment redesign.

## Canonical requirement layers

| File | Purpose | Policy |
| --- | --- | --- |
| `requirements.txt` | default production/runtime install entrypoint | includes `requirements/runtime.txt` only |
| `requirements/runtime.txt` | 10 readable direct runtime requirements | constrained by `phase5.lock.txt`; no test packages |
| `requirements/test.txt` | canonical test environment | includes runtime plus 3 direct test requirements |
| `requirements/phase5.lock.txt` | exact resolved runtime + test environment | 57 exact pins |

Historical `requirements/baseline.lock.txt` and
`requirements/phase4.lock.txt` remain untouched.

| Artifact | SHA-256 |
| --- | --- |
| `requirements.txt` | `7f0ede8f86de273980eb9064381dde9d2d9fd5f73b818b02325d1f017a4cbce3` |
| `requirements/runtime.txt` | `5168ad6009a793e1e05cf2df8ce925db0c9c12153e9379a74a4281b8338b7de1` |
| `requirements/test.txt` | `71e14cd63b7c85ee6b28f1b4ad9abe27cb420b5b8b61592a27a7daead82ec28e` |
| `requirements/phase5.lock.txt` | `894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29` |

## Clean reinstall proof

`.venv-phase5-verify` was created from `/usr/local/bin/python3.13` without
system site-packages or copied site-packages. The validation sequence was:

1. install `requirements.txt` to prove the root runtime entrypoint;
2. install `requirements/test.txt` to add the canonical test tools;
3. sort `pip freeze` and compare it with `requirements/phase5.lock.txt`;
4. run the complete startup, database, test, coverage, security, and audit
   gates.

The sorted freeze has 57 lines and has no diff from the sorted Phase 5 lock.

| Reproducibility control | Result |
| --- | --- |
| Python in new venv | 3.13.15 |
| Django in new venv | 5.2.17 |
| root runtime install | PASS |
| canonical test install | PASS |
| freeze vs exact lock | PASS; zero diff |
| `pip check` | PASS; no broken requirements |
| Django import/setup | PASS |
| WSGI / ASGI imports | PASS / PASS |
| `manage.py check` | PASS |
| `makemigrations --check --dry-run` | PASS; no changes |
| fresh PostgreSQL migration | PASS; 70 graph rows; temporary DB removed |
| definitive security gate | PASS; 52 / 88 / 13 / 153 |
| dependency audit | PASS; no known vulnerabilities |

## Resolver decisions

- ReportLab 4.4.10 is the newest selected secure release satisfying
  xhtml2pdf 0.2.17's declared `reportlab<5` boundary; ReportLab 5 was not forced.
- Autobahn 23.6.2 is an exact transitive constraint because the newer
  Autobahn/cbor2 closure required an unavailable Rust build on this macOS
  x86_64 host. The selected version is compatible with Daphne 4.2.3, passes all
  ASGI/WebSocket gates, and has no final audit finding.
- psycopg2 was retained and patched; psycopg 3 was not introduced.
- The audit tool remains isolated in `.venv-phase5-audit` and is not part of
  production/runtime requirements.

`FINAL_REPRODUCIBLE_ENVIRONMENT_STATUS = PASS`
