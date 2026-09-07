# Phase 12 — Pre-action baseline

Fecha de ejecución: 2026-09-05. Solo Gates 0–5 de la primera ejecución;
ninguna acción externa, staging, commit, tag, push ni modificación de producto.
El estado general queda BLOCKED_FOR_USER_ACTION por revisión de procedencia, no
por una aprobación de producción. READY_FOR_PRODUCTION = NO.

## Gate 0: evidencia leída

- `docs/modernization/phase-11/00B_RESUMED_BASELINE_AFTER_11A.md`
- `docs/modernization/phase-11/00_PRE_CHANGE_BASELINE.md`
- `docs/modernization/phase-11/01_PRODUCTION_ENVIRONMENT_CONTRACT.md`
- `docs/modernization/phase-11/02_STATIC_ASSET_DEPLOYMENT.md`
- `docs/modernization/phase-11/03_PRIVATE_BACKEND_NETWORK_CONTRACT.md`
- `docs/modernization/phase-11/04_TLS_DOMAIN_RUNBOOK.md`
- `docs/modernization/phase-11/05_HSTS_DECISION.md`
- `docs/modernization/phase-11/06_AUDIT_RETENTION_DECISION.md`
- `docs/modernization/phase-11/07_CAPTURE_REQUEST_SIZE_POLICY.md`
- `docs/modernization/phase-11/08_SECRET_ROTATION_CHECKLIST.md`
- `docs/modernization/phase-11/09_GIT_HISTORY_PRECHECK.md`
- `docs/modernization/phase-11/10_SQLITE_LEGACY_DISPOSITION.md`
- `docs/modernization/phase-11/11_PRODUCTION_LOGGING_POLICY.md`
- `docs/modernization/phase-11/12_POSTGRESQL_BACKUP_RESTORE_RUNBOOK.md`
- `docs/modernization/phase-11/13_PRODUCTION_CUTOVER_RUNBOOK.md`
- `docs/modernization/phase-11/14_PRODUCTION_ROLLBACK_RUNBOOK.md`
- `docs/modernization/phase-11/15_MANUAL_PRODUCTION_CHECKLIST.md`
- `docs/modernization/phase-11/16_PRODUCTION_READINESS_MATRIX.md`
- `docs/modernization/phase-11/17_CHECKPOINT_MANIFEST.md`
- `docs/modernization/phase-11a/06_PHASE11_RESUME_HANDOFF.md`
- `docs/modernization/phase-11a/07_CHECKPOINT_MANIFEST.md`

Además, todos los checkpoints P4–P11/11A y P4/01_REPOSITORY_CHANGE_PROVENANCE,
con sus rutas exactas registradas en 01_RELEASE_CANDIDATE_FILE_MANIFEST.
El intento histórico Phase 11 BLOCKED y la reparación Phase 11A PASS permanecen
sin editar; Phase 11 final PASS es el baseline relevante, no el intento fallido.
Se preservan decisiones externas pendientes, PostgreSQL-only, aislamiento de tests,
contrato privado de backends/media y todas las protecciones de datos.

## Git antes de cualquier edición

Lecturas realizadas: git status; git status --porcelain=v1; git diff --stat;
git branch --show-current; git rev-parse HEAD. Ningún comando Git mutante.
Los nombres clínicos de status/diff no se reproducen.

| Campo | Resultado inicial |
| --- | --- |
| Branch / HEAD | main / c45f19188b3b990dd2fb39a9387204199d6cf261 |
| Porcelain agrupado | 113 entradas: 54 M, 19 D, 40 ?? |
| Porcelain expandido | 552 paths: 54 M, 19 D, 479 ?? físicos |
| Tracked diff stat | 73 files, +896 / -2113 |
| Staged paths | 0 |
| Archivos rastreados | 241; 114 son material que se debe excluir del futuro árbol |
| Código/env del cierre Phase 11 | 304/304 huellas coincidentes |
| Inventario previo adicional | 575 huellas fuente/config/docs; sin cambios durante la verificación |

Todo el diff anterior pertenece al trabajo preexistente del usuario y a fases
anteriores. No se atribuye a esta ejecución. Los documentos Phase 12 se escriben
SOLO después de finalizar el nuevo Gate 1, respetando «before modifying anything»;
por eso se difiere la materialización del documento pedido por Gate 0.

## Gate 1: comandos y aislamiento

Se ejecutó scripts/preproduction_gate.sh SIN MODIFICAR. Este gate contiene las
invocaciones reales solicitadas, no se sustituyeron por resultados históricos:

- migrate/check en una base fresca aislada; tests/audit + rate_limit + deployment;
- manage.py check y makemigrations --check --dry-run;
- scripts/security_gate.sh, con check/deploy, pip check, characterization,
  security_baseline --runxfail, hardening, pytest tests/ -q y drift final;
- pip check y pip-audit sobre el site-packages del intérprete verificado;
- npm run typecheck, npm run lint, npm test -- --run, npm run build y
  npm audit --audit-level=high (el script test ya es vitest run);
- sintaxis shell, smoke local, proxy Nginx sintético, hashes protegidos.

No se duplicó la suite completa solo para conseguir una segunda línea de PASS.
Variables de prueba: DJANGO_SETTINGS_MODULE=exam_core.settings_test,
TEST_DB_NAME=test_diagnosys_phase2, host localhost, port 5434. Valores de password
/secret suministrados al gate son sintéticos; no se registran valores reales.
Intérprete .venv-phase5-verify/bin/python; auditor .venv-phase5-audit/bin/pip-audit;
PATH apunta al Node 24.20.0 ya existente, no al Node del sistema.
No se ejecutaron suites DB en paralelo. El gate rechaza sustituir su DB fresco si
ya existe. Media/static de tests son temporales. No se genera ni instala TLS real.

## Gate 1: resultado nuevo de esta ejecución

`BASELINE_AUTOMATED_STATUS = PASS`; scripts/preproduction_gate.sh terminó con exit 0.
No hubo edición de fuente ni modificación del gate para obtener este resultado.

| Comprobación | Resultado |
| --- | --- |
| Fresh PostgreSQL migrate / check | PASS; DB sintético creado por el gate y retirado |
| Audit/rate/deployment | 133 PASS, 181.35 s |
| Django check | PASS |
| Drift makemigrations --check --dry-run | No changes detected |
| Deploy check | Solo W005 y W021, decisiones externas ya documentadas |
| Characterization | 52 PASS, 157.33 s |
| Security baseline --runxfail | 88 PASS, 371.65 s; ninguna xfail ocultada |
| Security hardening | 20 PASS, 27.71 s |
| Suite backend completa | 388 PASS, 1033.86 s (17:13) |
| Security gate | DIAGNOSYS_SECURITY_GATE=PASS |
| pip check | PASS: No broken requirements found |
| Lock Python instalado | 57/57 pins coincidentes; pip 26.2 es herramienta adicional |
| pip-audit | No known vulnerabilities found; Critical 0 / High 0 |
| Frontend typecheck / lint | PASS / PASS |
| Frontend tests | 146 PASS, 21 archivos, 47.66 s |
| Frontend production build | PASS, 160 módulos; tres artefactos con hashes sin cambios |
| npm audit | 0 vulnerabilities; Critical 0 / High 0 |
| Smoke local HTTP | SMOKE_PASS_LOCAL_HTTP_FIXTURE |
| Nginx rutas/headers/body/WebSocket/privacy | PASS |
| Migraciones protegidas | 9/9 + audit 0001: hashes PASS |
| Limiter y cuatro tests protegidos | hashes PASS |
| Preproduction gate | PREPRODUCTION_AUTOMATED_GATE=PASS |
| Certificado TLS real / acciones productivas | MANUAL_ACTION_REQUIRED / PENDING |

Tras pytest, makemigrations advierte que test_diagnosys_phase2 ya fue eliminado,
y luego informa No changes detected. Es el aviso documentado antes de Phase 12,
no un fallback a la base runtime. La migración/check en un DB fresco se comprobó
por separado. Se confirmó que no queda ninguno de los dos DB de prueba del gate.

Los tiempos fueron mayores que algunos registros de Phase 11; se consignan los
actuales sin afirmar equivalencia de rendimiento ni atribuir una causa no medida.
No había un umbral de benchmark en el gate. PASS describe checks, resultados de
pruebas, drift y auditorías; no una aceptación clínica/operativa externa.

## Preservación de datos y alcance de escrituras

Se compararon streams pg_dump --data-only y --schema-only con transacciones forzadas
read-only (PGOPTIONS=-c default_transaction_read_only=on). Se normalizan únicamente
las líneas aleatorias de restrict/unrestrict. No se guardaron ni mostraron dumps.
SQLite y media se leen solo para SHA-256, sin abrir SQLite para escritura ni copiar
archivos clínicos. Las siguientes huellas antes/después coinciden:

| Artefacto | SHA-256 previo = final |
| --- | --- |
| PostgreSQL datos normalizados | `de9efdae82c3662940261de011738ab4c6609add61e09c8ef384a0fe1dede544` |
| PostgreSQL schema normalizado | `d26670d3b31e53a7872cea45e5d4961eb3d2710954b1c15ddc46b0a4c0dbe05e` |
| db.sqlite3 | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Árbol media, 487 archivos | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` |

DIAGNOSYSDB_DATA_WRITES=0; DIAGNOSYSDB_SCHEMA_WRITES=0;
SQLITE_WRITES=0; REAL_MEDIA_WRITES=0. Los DB/media sintéticos de tests son el único
estado de datos mutable autorizado por esta validación; no son backups ni datos
productivos. No se ha borrado, migrado, copiado ni desversionado SQLite/media real.

## Resultado y punto de parada

Los únicos archivos propios de Phase 12 son 00_PRE_ACTION_BASELINE.md,
01_RELEASE_CANDIDATE_FILE_MANIFEST.md, 02_RELEASE_COMMIT_PLAN.md y
03_RELEASE_ARTIFACT_MANIFEST.md. No se editaron fuentes, tests, models, migrations,
dependencias, configuración ni documentación previa. Antes/después: 575 huellas
previas idénticas; HEAD/index conservados, staged 0. Con los documentos nuevos:
54 M, 19 D, 483 untracked físicos; 556 paths totales.

La revisión manual encuentra 12 archivos con UNKNOWN_HUNKS entre los 13 mixtos;
3 cambios exclusivamente preexistentes también necesitan aprobación individual.
RC_INCLUDE=499 propuestas (498 presentes + 1 eliminación); RC_HOLD=15;
RC_EXCLUDE=42 dentro del diff y 114 en todo el árbol rastreado.
No desplegar el conjunto elegible incompleto ni interpretar pruebas PASS como
aprobación de propiedad, seguridad de todo el historial o aceptación clínica.

SAFE_RELEASE_COMPOSITION=NO; COMMIT_PLAN=BLOCKED;
PHASE_12_STATUS=BLOCKED_FOR_USER_ACTION; READY_FOR_PRODUCTION=NO.
Resolver los paths/hunks y decisiones de índice enumerados en 01/02; después
se podrá solicitar APPROVE_RELEASE_CANDIDATE_PLAN. No se empezó Gate 6.

No ejecutado: staging, commit, tag/push, rotación/revocación externa, remediación
Git histórica, DNS, emisión/instalación TLS, firewall, cambios/migraciones de DB
productivo, despliegue, backups reales, restore drill ni aceptación externa.
Los documentos 04–07 no se crean: no existe evidencia externa nueva que registrar.
