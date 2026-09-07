# Phase 4 dependency inventory

## Method and result

The 50 declarations in the pre-cleanup root `requirements.txt` were checked
against all Python imports, Django settings, URL/ASGI/WSGI startup, PDF and
Channels paths, scripts, tests, management entrypoints and runtime-controlling
documentation. Dynamic Celery/Flask/SQLAlchemy/OAuth imports and deployment
bootstrap were also searched. The canonical runtime now has 10 direct
dependencies. Forty-five old direct declarations were removed; 31 packages are
absent from `.venv-phase4`, while 14 remain only as legitimate transitives.

Advisory counts below are the Phase 3D snapshot counts for that exact version;
zero means no known advisory in that snapshot, not a security guarantee.

## Pre-cleanup direct declarations

| Package/version | Declared | Imported/config referenced | Runtime required | Test/dev/legacy | Unused or transitive-only | Advisories | Decision |
| --- | --- | --- | --- | --- | --- | ---: | --- |
| alembic 1.15.2 | yes | no | no | none | unused; Flask migration stack | 0 | REMOVE_UNUSED |
| asgiref 3.8.1 | yes | tests; Django/Channels dependency | yes, transitive | tests | transitive-only | 0 | KEEP_RUNTIME |
| blinker 1.9.0 | yes | no | no | none | unused Flask transitive | 0 | REMOVE_UNUSED |
| cachetools 5.5.2 | yes | no | no | none | unused Google-auth transitive | 0 | REMOVE_UNUSED |
| certifi 2025.4.26 | yes | no direct import | yes, PDF transitives | none | transitive-only | 0 | KEEP_RUNTIME |
| charset-normalizer 3.4.2 | yes | no direct import | yes, PDF transitives | none | transitive-only | 0 | KEEP_RUNTIME |
| click 8.1.8 | yes | no direct import | yes, pyHanko/PDF | PDF legacy | transitive-only | 1 | KEEP_RUNTIME |
| colorama 0.4.6 | yes | no | no | none | unused | 0 | REMOVE_UNUSED |
| Django 5.1.4 | yes | pervasive | yes | current frozen framework | no | 29 | UPGRADE_IN_PHASE_5 |
| django-cors-headers 4.6.0 | yes | no middleware/app configuration | no | none | unused | 0 | REMOVE_UNUSED |
| djangorestframework 3.15.2 | yes | `user/views.py`, installed app | yes | current API endpoint | no | 0 | KEEP_RUNTIME |
| djangorestframework-simplejwt 5.3.1 | yes | no | no | none | unused JWT stack | 1 | REMOVE_UNUSED |
| Flask 3.1.0 | yes | no | no | none | unused second framework | 2 | REMOVE_UNUSED |
| flask-cors 5.0.1 | yes | no | no | none | unused Flask stack | 3 | REMOVE_UNUSED |
| Flask-Migrate 4.1.0 | yes | no | no | none | unused Flask stack | 0 | REMOVE_UNUSED |
| Flask-SQLAlchemy 3.1.1 | yes | no | no | none | unused Flask stack | 0 | REMOVE_UNUSED |
| google-auth 2.40.2 | yes | no | no | none | unused Google stack | 0 | REMOVE_UNUSED |
| google-auth-httplib2 0.2.0 | yes | no | no | none | unused Google stack | 0 | REMOVE_UNUSED |
| google-auth-oauthlib 1.2.2 | yes | no | no | none | unused Google stack | 0 | REMOVE_UNUSED |
| greenlet 3.1.1 | yes | no | no | none | unused SQLAlchemy transitive | 0 | REMOVE_UNUSED |
| gunicorn 23.0.0 | yes | external CLI only | deployment compatibility retained | legacy deployment | no in-repo launch config | 0 | KEEP_TEMPORARILY_FOR_LEGACY |
| httplib2 0.22.0 | yes | no | no | none | unused Google transitive | 2 | REMOVE_UNUSED |
| idna 3.10 | yes | no direct import | yes, HTTP/Channels transitives | none | transitive-only | 2 | KEEP_RUNTIME |
| itsdangerous 2.2.0 | yes | no | no | none | unused Flask transitive | 0 | REMOVE_UNUSED |
| Jinja2 3.1.6 | yes | no; Django templates configured | no | none | unused Flask transitive | 0 | REMOVE_UNUSED |
| Mako 1.3.10 | yes | no | no | none | unused Alembic transitive | 1 | REMOVE_UNUSED |
| MarkupSafe 3.0.2 | yes | no | no | none | unused Flask/Jinja transitive | 0 | REMOVE_UNUSED |
| oauthlib 3.2.2 | yes | no | no | none | unused OAuth stack | 0 | REMOVE_UNUSED |
| packaging 24.2 | yes | no direct import | yes, Gunicorn/test tooling | none | transitive-only | 0 | KEEP_RUNTIME |
| psycopg2 2.9.10 | yes | Django backend loads shared module | no separate need | duplicate legacy driver | duplicates binary distribution | 0 | REMOVE_UNUSED |
| psycopg2-binary 2.9.10 | yes | Django PostgreSQL backend | yes | current reproducible driver | no | 0 | KEEP_RUNTIME |
| pyasn1 0.6.1 | yes | no direct import | yes, Channels TLS chain | Channels legacy | transitive-only | 8 | KEEP_RUNTIME |
| pyasn1_modules 0.4.2 | yes | no direct import | yes, Channels TLS chain | Channels legacy | transitive-only | 0 | KEEP_RUNTIME |
| PyJWT 2.10.1 | yes | no | no | none | unused JWT/Google transitive | 12 | REMOVE_UNUSED |
| pyparsing 3.2.3 | yes | no | no | none | unused after stack cleanup | 0 | REMOVE_UNUSED |
| python-dateutil 2.9.0.post0 | yes | no | no | none | unused | 0 | REMOVE_UNUSED |
| python-dotenv 1.0.0 | yes | no; settings require process environment | no | none | unused | 1 | REMOVE_UNUSED |
| pytz 2024.1 | yes | user/patient/exam views | yes | current time conversion | no | 0 | KEEP_RUNTIME |
| requests 2.32.3 | yes | no direct app import | yes, pyHanko/PDF | PDF legacy | transitive-only | 2 | KEEP_RUNTIME |
| requests-oauthlib 2.0.0 | yes | no | no | none | unused OAuth stack | 0 | REMOVE_UNUSED |
| rsa 4.9.1 | yes | no | no | none | unused Google transitive | 0 | REMOVE_UNUSED |
| setuptools 75.6.0 | yes | no application use | no | environment/build bootstrap only | not a runtime dependency | 0 | REMOVE_UNUSED |
| six 1.16.0 | yes | no direct import | yes, PDF transitives | PDF legacy | transitive-only | 0 | KEEP_RUNTIME |
| SQLAlchemy 2.0.36 | yes | no | no | none | unused second ORM | 0 | REMOVE_UNUSED |
| sqlparse 0.5.3 | yes | no direct import | yes, Django dependency | framework legacy | transitive-only | 5 | KEEP_RUNTIME |
| tabulate 0.9.0 | yes | no | no | none | unused | 0 | REMOVE_UNUSED |
| typing_extensions 4.12.2 | yes | no direct import | yes, Channels/PDF transitives | none | transitive-only | 0 | KEEP_RUNTIME |
| tzdata 2024.1 | yes | no; app uses pytz/system zoneinfo | no on validated host | none | unused direct declaration | 0 | REMOVE_UNUSED |
| urllib3 2.4.0 | yes | no direct import | yes, requests/PDF | PDF legacy | transitive-only | 6 | KEEP_RUNTIME |
| Werkzeug 3.1.3 | yes | no | no | none | unused Flask transitive | 3 | REMOVE_UNUSED |

## Canonical direct runtime set

| Package/version | Evidence | Classification / decision |
| --- | --- | --- |
| Django 5.1.4 | framework, ORM, auth, sessions, migrations | KEEP_RUNTIME now; UPGRADE_IN_PHASE_5 |
| channels 3.0.5 | reachable ASGI WebSocket router and consumer | KEEP_TEMPORARILY_FOR_LEGACY; Channels modernization later |
| daphne 3.0.2 | current Channels ASGI server stack | KEEP_TEMPORARILY_FOR_LEGACY; Channels modernization later |
| djangorestframework 3.15.2 | active decorated login API response | KEEP_RUNTIME |
| gunicorn 23.0.0 | only documented WSGI deployment executable; external launch configuration unknown | KEEP_TEMPORARILY_FOR_LEGACY pending deployment decision |
| Pillow 10.2.0 | capture decoding plus Django image fields/PDF | KEEP_TEMPORARILY_FOR_LEGACY; upgrade with characterization |
| psycopg2-binary 2.9.10 | sole clean-environment PostgreSQL driver; wheel installs reproducibly on Python 3.11 | KEEP_RUNTIME; evaluate psycopg 3 only in a later phase |
| pytz 2024.1 | direct application imports | KEEP_RUNTIME |
| reportlab 3.6.13 | exact xhtml2pdf-compatible legacy renderer dependency | KEEP_TEMPORARILY_FOR_LEGACY |
| xhtml2pdf 0.2.11 | active report generation | KEEP_TEMPORARILY_FOR_LEGACY; PDF_MODERNIZATION |

`psycopg2` and `psycopg2-binary` previously installed the same import module.
The clean environment contains only `psycopg2-binary==2.9.10`; fresh PostgreSQL
migrations and the complete suite pass. Psycopg 3/backend changes remain out of
scope.

Celery was neither declared in the validated locks nor installed. Its dead
source scaffold was removed under the independent final audit.

## Test-only direct set

`requirements/test.txt` references the runtime set and adds only
`pytest==8.3.5`, `pytest-django==4.11.1` and `pytest-cov==6.0.0`. No development
requirements file was created because no additional development-only tool is
needed for the reproducible baseline.
