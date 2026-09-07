# Fase 1 — reconciliación de dependencias

## Baselines observados

| Fuente | Python | Django | Estado |
|---|---:|---:|---|
| Bytecode rastreado | 3.11 | desconocido | Evidencia de un runtime anterior; Python 3.11 no está instalado |
| Git HEAD `requirements.txt` | no fijado | 4.2.6 | Incluía Channels 3.0.5, Daphne 3.0.2 y xhtml2pdf 0.2.11 |
| Worktree `requirements.txt` | no fijado | 5.1.4 | 50 paquetes tipo `pip freeze`; omite imports runtime |
| `.venv` previo | 3.12.10 | no instalado | No operativo; se preservó |
| `.venv-baseline` | 3.12.10 | 5.1.4 | Parcial: Django/models cargan, URLs no |

Versiones Python disponibles: 3.9.6 del sistema, 3.12.10 y 3.13.13. Se eligió 3.12.10 porque Django 5.1 no admite 3.9, 3.13 pertenece al target futuro y 3.11 —la evidencia histórica más fuerte— no está disponible. No se instaló otra versión de Python.

## Django baseline

```text
WORKTREE_DECLARED_DJANGO = 5.1.4
LAST_TRACKED_DJANGO = 4.2.6
BASELINE_DJANGO_ATTEMPT = 5.1.4
```

Existe evidencia suficiente de que el worktree fue ejecutado con la línea 5.1.x: `requirements.txt` la fija, PostgreSQL contiene todos los cambios de los modelos actuales y las nueve migraciones locales están aplicadas. Con Django 5.1.4, `django.setup()` carga los nueve modelos sin error. No se actualizó Django.

## Clasificación de requirements actual

“Usado” significa import directo o requisito runtime/configurado. Los pins transitivos no se consideran dependencias directas de la aplicación.

| Paquete | Clasificación | Evidencia/observación |
|---|---|---|
| alembic | DECLARED_NOT_USED | No SQLAlchemy migrations |
| asgiref | DECLARED_AND_USED | Transitiva de Django/ASGI |
| blinker | DECLARED_NOT_USED | Transitiva Flask |
| cachetools | DECLARED_NOT_USED | Transitiva Google auth |
| certifi | DECLARED_NOT_USED | Pin transitivo de requests |
| charset-normalizer | DECLARED_NOT_USED | Pin transitivo de requests |
| click | DECLARED_NOT_USED | CLI Flask |
| colorama | DECLARED_NOT_USED | Transitiva CLI |
| Django | DECLARED_AND_USED | Framework; 5.1.4 |
| django-cors-headers | DECLARED_NOT_USED | No está configurado |
| djangorestframework | DECLARED_AND_USED | Login API en `user/views.py` |
| djangorestframework-simplejwt | DECLARED_NOT_USED | Sin imports/configuración JWT |
| Flask | DECLARED_NOT_USED | Segundo framework sin uso |
| flask-cors | DECLARED_NOT_USED | Sin aplicación Flask |
| Flask-Migrate | DECLARED_NOT_USED | Sin aplicación Flask |
| Flask-SQLAlchemy | DECLARED_NOT_USED | Sin aplicación Flask |
| google-auth | DECLARED_NOT_USED | Sin integración Google |
| google-auth-httplib2 | DECLARED_NOT_USED | Sin integración Google |
| google-auth-oauthlib | DECLARED_NOT_USED | Sin integración Google |
| greenlet | DECLARED_NOT_USED | Transitiva SQLAlchemy |
| gunicorn | UNKNOWN | Declarado para deployment, sin configuración verificable |
| httplib2 | DECLARED_NOT_USED | Sin llamadas externas |
| idna | DECLARED_NOT_USED | Pin transitivo |
| itsdangerous | DECLARED_NOT_USED | Transitiva Flask |
| Jinja2 | DECLARED_NOT_USED | Django usa su template backend |
| Mako | DECLARED_NOT_USED | Transitiva Alembic |
| MarkupSafe | DECLARED_NOT_USED | Transitiva Jinja/Flask |
| oauthlib | DECLARED_NOT_USED | Sin OAuth |
| packaging | DECLARED_NOT_USED | Tooling/transitiva |
| psycopg2 | VERSION_CONFLICT | Driver duplicado con binary |
| psycopg2-binary | VERSION_CONFLICT | Driver duplicado con source package |
| pyasn1 | DECLARED_NOT_USED | Transitiva Google/RSA |
| pyasn1_modules | DECLARED_NOT_USED | Transitiva Google/RSA |
| PyJWT | DECLARED_NOT_USED | JWT no utilizado |
| pyparsing | DECLARED_NOT_USED | Transitiva |
| python-dateutil | DECLARED_NOT_USED | Sin imports |
| python-dotenv | DECLARED_NOT_USED | Settings no carga `.env` |
| pytz | DECLARED_AND_USED | Imports en las apps |
| requests | DECLARED_NOT_USED | Sin llamadas HTTP observadas |
| requests-oauthlib | DECLARED_NOT_USED | Sin OAuth |
| rsa | DECLARED_NOT_USED | Transitiva Google |
| setuptools | DECLARED_NOT_USED | Build tooling, no runtime |
| six | DECLARED_NOT_USED | Compatibilidad legacy |
| SQLAlchemy | DECLARED_NOT_USED | Segundo ORM sin uso |
| sqlparse | DECLARED_AND_USED | Transitiva Django |
| tabulate | DECLARED_NOT_USED | Sin imports |
| typing_extensions | DECLARED_NOT_USED | Pin transitivo |
| tzdata | UNKNOWN | Condicional por plataforma |
| urllib3 | DECLARED_NOT_USED | Pin transitivo |
| Werkzeug | DECLARED_NOT_USED | Transitiva Flask |

No se eliminó ni modificó ningún pin.

## Dependencias usadas y no declaradas

| Dependencia | Ubicación | Estado del intento |
|---|---|---|
| Pillow 10.2.0 | `exam/views.py`, ImageFields | MISSING_RUNTIME_DEPENDENCY en requirements; instalada solo en `.venv-baseline` |
| xhtml2pdf 0.2.11 | `exam/views.py` | MISSING_RUNTIME_DEPENDENCY; instalación bloqueada |
| reportlab 3.6.13 | transitiva/histórica de PDF | No compila con Python 3.12 en este host |
| channels 3.0.5 | ASGI y consumer | MISSING_RUNTIME_DEPENDENCY; instalación bloqueada por transitivas actuales |
| daphne 3.0.2 | servidor histórico Channels | MISSING_RUNTIME_DEPENDENCY; instalación bloqueada |
| celery | `exam_core/celery.py` | MISSING_RUNTIME_DEPENDENCY, pero solo scaffold sin uso; no se instaló |

## Instalaciones realizadas

Dentro de `.venv-baseline` exclusivamente:

1. Las 50 entradas exactas de `requirements.txt`: instalación correcta.
2. `Pillow==10.2.0`, recuperado del requirements histórico: instalación correcta.
3. `xhtml2pdf==0.2.11` + `reportlab==3.6.13`: intento fallido, sin instalación. ReportLab requiere headers/build no disponibles para Python 3.12 (`ft2build.h`).
4. `channels==3.0.5` + `daphne==3.0.2`: intento fallido, sin instalación. El resolver actual seleccionó una cadena que intenta compilar `cbor2` y requiere Rust, no instalado.

No se actualizó pip, no se instaló Rust/Freetype/Python y no se modificó el sistema.

## Conflictos de versión y reproducibilidad

1. El worktree fija Django 5.1.4, mientras el último requirements versionado fijaba 4.2.6.
2. `psycopg2` y `psycopg2-binary` instalan el mismo módulo y no deben coexistir en el lock final.
3. El stack PDF histórico requiere ReportLab `<4`; su último release compatible histórico no ofrece un build utilizable aquí para Python 3.12.
4. Channels/Daphne antiguos tienen dependencias transitivas sin pins; resolverlos en 2026 no reproduce el entorno original.
5. Los `.pyc` 3.11 sugieren que Python 3.11 era el runtime previo, pero no está disponible y esta fase prohíbe instalarlo.
6. `pip check` pasa para el subconjunto instalado; esto no prueba que la aplicación sea funcional.

## Baseline lock

```text
BASELINE_LOCK_CREATED = NO
```

`requirements/baseline.lock.txt` no se creó porque `manage.py check` no puede importar las URLs. Congelar el entorno incompleto daría una fotografía instalable pero no un baseline funcional.

## Ruta requerida para cerrar el baseline

1. Autorizar un runtime Python 3.11 aislado, sin reemplazar `.venv`, o autorizar explícitamente una actualización PDF/Channels compatible con 3.12 después de golden tests.
2. Recuperar el lock o artefacto de despliegue histórico si existe.
3. Instalar xhtml2pdf/reportlab y Channels/Daphne con transitivas exactas.
4. Ejecutar import de WSGI/ASGI, `manage.py check`, `showmigrations --plan` y smoke de PDF sobre datos sintéticos.
5. Solo tras esos PASS generar `requirements/baseline.lock.txt` desde ese entorno exacto.
