# Fase 1 — entorno reproducible

## Resultado

```text
BASELINE_STATUS = PARTIAL
BASELINE_VENV_CREATED = YES
BASELINE_LOCK_CREATED = NO
```

Se creó `.venv-baseline/` separado y se añadió a `.gitignore`. El `.venv/` previo permanece intacto. No se instaló ni actualizó software del sistema.

## Runtime elegido

| Componente | Valor |
|---|---|
| Host principal | Python 3.12.10 |
| Baseline | Python 3.12.10 |
| Django | 5.1.4 |
| DRF | 3.15.2 |
| Driver instalado | psycopg2 2.9.10 y psycopg2-binary 2.9.10, conflicto heredado |
| PostgreSQL client | 17.5 |

Python 3.12 fue el único runtime disponible compatible con Django 5.1 sin introducir Python 3.13 target. El bytecode demuestra uso anterior de 3.11, pero esa versión no está instalada y no se autorizó instalarla.

## Construcción realizada

```bash
/Library/Frameworks/Python.framework/Versions/3.12/bin/python3.12 -m venv .venv-baseline
.venv-baseline/bin/python -m pip install --requirement requirements.txt
.venv-baseline/bin/python -m pip install Pillow==10.2.0
```

Los dos primeros pasos instalaron las 50 entradas declaradas. Pillow se añadió porque el import de `exam/views.py` lo exige y el pin 10.2.0 existe en el requirements histórico.

Intentos registrados pero no instalados:

```text
xhtml2pdf==0.2.11 + reportlab==3.6.13 -> FAIL, build incompatible con Python 3.12/headers disponibles
channels==3.0.5 + daphne==3.0.2 -> FAIL, dependencia cbor2 requiere Rust en la resolución actual
```

No se forzó una versión moderna de xhtml2pdf, ReportLab, Channels o Daphne porque cambiaría el comportamiento legacy antes de sus characterization/golden tests.

## Configuración reproducible

- `.env.example` fue creado solo como plantilla ficticia.
- El código actual no lee variables de entorno; la plantilla no cambia su comportamiento.
- Settings continúa apuntando a `diagnosysdb` en localhost 5432.
- La base local asociada está en 5434; no se alteró settings para conseguir un PASS.
- SQLite no fue usado como fallback.

## Validaciones

| Validación | Resultado | Evidencia |
|---|---|---|
| `python -m compileall` | PASS | Código y migraciones compilan; pycache fue dirigido a `/tmp` |
| `import django` | PASS | Django 5.1.4 |
| `django.setup()` + modelos | PASS | 9 modelos propios cargados |
| WSGI import | PASS | `exam_core.wsgi` carga |
| ASGI import | FAIL | Falta `channels` |
| `python manage.py check` | FAIL | Falta `xhtml2pdf` al importar URLs |
| `showmigrations --plan` | FAIL | Mismo bloqueo de import antes de consultar DB |
| `pip check` | PASS | El subconjunto instalado no declara dependencias rotas |
| PostgreSQL configurado 5432 | BLOCKED | Sin servicio |
| PostgreSQL descubierto 5434 | PASS read-only | No está cableado al settings actual |

## Tests actuales

```text
CURRENT_TEST_COUNT = 0
CURRENT_TEST_RESULT = NOT_AVAILABLE
```

Los cuatro `tests.py` son placeholders. No se escribieron characterization tests en esta fase.

## Por qué no existe baseline.lock.txt

Un lock válido debe poder instalarse y ejecutar el comportamiento actual. Este entorno no puede importar las URLs ni ASGI y no prueba PDF. `pip freeze` de este intento perpetuaría un estado parcial y ocultaría los fallos históricos. El lock se generará únicamente tras resolver los dos stacks faltantes y obtener checks/smokes verdes.

## Bloqueadores técnicos exactos

1. Python 3.11, sugerido por los bytecodes y compatible con el stack histórico, no está disponible.
2. ReportLab 3.6.13 no construye en el Python 3.12 disponible; xhtml2pdf 0.2.11 exige ReportLab `<4`.
3. Channels/Daphne no tienen lock transitivo; la resolución actual termina en un build Rust no disponible.
4. `requirements.txt` omite los cuatro componentes y no puede reconstruir el sistema por sí solo.
5. El settings apunta a 5432, mientras la base local asociada está en 5434.

## Cierre requerido

- Preferencia: recuperar el runtime/lock/artefacto Python 3.11 original.
- Alternativa que requiere una decisión nueva: validar versiones PDF/Channels compatibles con Python 3.12 mediante golden y WebSocket characterization tests.
- Conectar un entorno local seguro a una copia PostgreSQL, nunca a SQLite.
- Conseguir PASS de WSGI, ASGI, `check` y `showmigrations --plan`.
- Generar entonces el lock exacto e instalarlo por segunda vez en un entorno limpio.
