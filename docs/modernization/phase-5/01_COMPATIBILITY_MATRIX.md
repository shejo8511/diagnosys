# Phase 5 compatibility matrix

Evidence checked on 2026-08-29 before changing an environment. Candidate
versions are exact current stable releases reported by PyPI unless a dependency
constraint requires a lower compatible release. A candidate is not accepted
until its isolated stage passes all gates.

## Runtime dependencies

| Package | Current | Target candidate | Python 3.13 | Django 5.2 | Security fix required | Breaking-change risk | Order | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Django | 5.1.4 | 5.2.17 | YES; 5.2 officially supports 3.13 | target | YES | MEDIUM | C | Explicit LTS target; Python `>=3.10`; PostgreSQL 14+ supported. |
| channels | 3.0.5 | 4.3.2 | YES; Python `>=3.9` | YES; Django `>=4.2` | ecosystem fixes | HIGH | A | Major upgrade; Daphne decoupled; explicit HTTP ASGI routing already present. |
| daphne | 3.0.2 | 4.2.3 | YES; Python `>=3.9` | YES through ASGI/Django | ecosystem fixes | HIGH | A | Required by this deployment; no Redis dependency. |
| djangorestframework | 3.15.2 | 3.18.0 | YES; Python `>=3.10` | YES; 3.18 requires Django `>=5.2` | audit-driven | MEDIUM | E | Not upgraded before Django because target metadata requires 5.2. No API work is authorized. |
| gunicorn | 23.0.0 | 26.2.0 | YES; Python `>=3.10` | framework-neutral WSGI | audit-driven | MEDIUM | E | Deployment/config smoke required; no deployment redesign. |
| Pillow | 10.2.0 | 12.3.0 | YES; Python `>=3.10` | framework-neutral | YES | HIGH | B | Phase 4 maps multiple high findings; capture and PDF regression required. |
| psycopg2-binary | 2.9.10 | 2.9.12 | YES; Python `>=3.9` | YES | audit-driven | LOW | E | Keep psycopg2; do not migrate to psycopg 3. |
| pytz | 2024.1 | 2026.3.post1 | YES | YES | audit-driven | LOW | E | Retained because application code imports it directly. |
| reportlab | 3.6.13 | 4.4.10 | YES; Python `>=3.9` | framework-neutral | YES | HIGH | B | Latest stable below 5; xhtml2pdf 0.2.17 requires `reportlab>=4.0.4,<5`, so ReportLab 5.0.1 is excluded. |
| xhtml2pdf | 0.2.11 | 0.2.17 | YES; metadata Python `>=3.8`, project tested 3.13 pre-release | framework-neutral | YES | HIGH | B | Latest stable; retains the existing engine; exact PDF/capture contract must pass. |

The direct runtime count remains 10. Transitive packages are resolved and
audited at each checkpoint; they are not promoted to direct requirements merely
to reproduce a freeze.

## Test dependencies

| Package | Current | Target candidate | Python 3.13 | Django 5.2 | Order | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| pytest | 8.3.5 | 9.1.1 | YES; Python `>=3.10` | framework-neutral | E | Upgrade only after platform gates so test-runner behavior is isolated. |
| pytest-django | 4.11.1 | 4.14.0 | YES; Python `>=3.10` | YES; Django 5.2 extra supported | E | Target retains pytest `>=7` compatibility. |
| pytest-cov | 6.0.0 | 7.1.0 | YES; Python `>=3.9` | framework-neutral | E | Requires coverage `>=7.10.6`. |

## Platform evidence

- [Python 3.13.15 release](https://www.python.org/downloads/release/python-31315/):
  standard CPython maintenance release dated 2026-08-05. The experimental
  free-threaded build is explicitly not selected.
- [Django 5.2 release notes](https://docs.djangoproject.com/en/5.2/releases/5.2/):
  5.2 is LTS, supports Python 3.10–3.14 (3.14 as of 5.2.8), and supports
  PostgreSQL 14+.
- [Channels 4.0 release notes](https://channels.readthedocs.io/en/latest/releases/4.0.0.html):
  Daphne became optional, Daphne 4+ is required when used, `runserver` moved to
  Daphne, deprecated Django ASGI wrappers were removed, and HTTP routing in
  `ProtocolTypeRouter` must be explicit.
- [Channels 4.3.2 release notes](https://channels.readthedocs.io/en/latest/releases/4.3.2.html)
  and [PyPI metadata](https://pypi.org/project/channels/4.3.2/) identify 4.3.2
  as current stable with Django `>=4.2` and Python `>=3.9`.
- [Daphne 4.2.3 metadata](https://pypi.org/project/daphne/4.2.3/) requires Python
  `>=3.9`, ASGIRef `>=3.5.2,<4`, and Twisted `>=22.4`.
- [xhtml2pdf 0.2.17 metadata](https://pypi.org/project/xhtml2pdf/0.2.17/) requires
  ReportLab `>=4.0.4,<5` and Pillow `>=8.1.1`; its release added Python 3.13
  testing and a ReDoS fix.
- [Pillow 12.0 release notes](https://pillow.readthedocs.io/en/stable/releasenotes/12.0.0.html)
  document removals in the 12.x boundary; searches found no project use of the
  removed ImageCms, ImageMath, Iptc, or BGR APIs. The target
  [Pillow 12.3.0 metadata](https://pypi.org/project/pillow/12.3.0/) requires
  Python `>=3.10`.
- [ReportLab 4.4.10 metadata](https://pypi.org/project/reportlab/4.4.10/) supports
  Python `>=3.9` and is the newest candidate satisfying xhtml2pdf's `<5` bound.

Package metadata also verified the candidates for
[DRF 3.18.0](https://pypi.org/project/djangorestframework/3.18.0/),
[Gunicorn 26.2.0](https://pypi.org/project/gunicorn/26.2.0/),
[psycopg2-binary 2.9.12](https://pypi.org/project/psycopg2-binary/2.9.12/),
[pytest 9.1.1](https://pypi.org/project/pytest/9.1.1/),
[pytest-django 4.14.0](https://pypi.org/project/pytest-django/4.14.0/), and
[pytest-cov 7.1.0](https://pypi.org/project/pytest-cov/7.1.0/).

## Upgrade-order decision

The requested A → B → C → D → E order is supported by metadata and remains
unchanged. The only explicit constraint is that DRF 3.18.0 belongs in Stage E,
after Django 5.2, because it declares Django `>=5.2`. ReportLab is deliberately
held to 4.4.10 rather than the absolute latest major.

`COMPATIBILITY_MATRIX_STATUS = PASS_FOR_STAGED_VALIDATION`
