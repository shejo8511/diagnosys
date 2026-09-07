# CURRENT — Phase 12D.1: candidato normalizado

Este suplemento tiene prioridad para el estado actual. El contenido anterior
conservado debajo es evidencia histórica de Phase 12/12A: sus expresiones
«actual», «vigente», índices vacíos, hashes y siguientes autorizaciones describen
aquellas ejecuciones, no sustituyen este suplemento ni autorizan repetir staging.

El propietario autorizó exactamente 26 eliminaciones de whitespace ordinario,
84 normalizaciones de EOF y seis conversiones de hard break Markdown a `<br>`.
No cambian palabras, funcionalidad, dependencias, rutas ni permisos. Se conservan
los 608 paths aprobados, las tres eliminaciones de producto y la exclusión de
SQLite/media/cache; no se repiten las 114 retiradas ni las 515 acciones originales.
Los cuatro documentos de manifiesto 01/02/03/04 reciben únicamente suplementos
de consistencia; no se reasigna autoría ni se borra la aprobación histórica.

La validación debe ejecutarse de nuevo sobre una materialización nueva del índice.
Los resultados efectivos, tree ID, blobs, modos y SHA-256 finales de los 608 archivos
se fijan exclusivamente en el manifiesto externo de Phase 12D.1, sin hashes
circulares de estos suplementos ni tree ID incrustado en documentación versionada.
Los PASS históricos no se presentan como una ejecución nueva.
RELEASE_SHA=NOT_YET_CREATED. RELEASE_COMMIT=NOT_YET_AUTHORIZED.
No commit/tag/push, historia, rotación externa ni despliegue quedan autorizados.

## Referencias actuales de artefactos normalizados

El suplemento CURRENT de 01 contiene el mapeo completo de 88 huellas antiguas a
vigentes, incluyendo 00_PRE_ACTION_BASELINE.md. Los hashes de requirements,
frontend y migraciones de las tablas inferiores no cambian. Las afirmaciones
históricas de hash actual o ausencia de staging se interpretan en su fase original.
Estas seis entradas destacan los cuatro snapshots mixtos y ambos documentos
con hard breaks; sus huellas actuales son las siguientes:

| Path | SHA-256 histórico BEFORE | SHA-256 vigente normalizado | Normalización |
| --- | --- | --- | --- |
| `company/templates/list_patient.html` | `b4b4eaee71e2f508899d5cab727f713b27871f58f0b89deb60387f43e4d8a189` | `684ff644357305e569e5e2405daa8278490bb1a759739283e67f91bd833cfa9b` | SEMANTIC_NEUTRAL_WHITESPACE |
| `docs/modernization/00_EXECUTIVE_SUMMARY.md` | `dc40a73f99ecbde6b5e30db4090164b5871199266f637572451de73067045766` | `2a7cada7661d17f23b38825566442f7e1ee8a25ff7e83ffeaa2c48e42ad752a6` | SEMANTIC_PRESERVING_MARKDOWN_BREAK_NORMALIZATION |
| `docs/modernization/10_DATABASE_MIGRATION.md` | `551b05ca7ab6e440fd54c0b755e330b3253795038a5dff1a49725a81de7b5d42` | `bd0d7f4c6449b7872a2dd1273d2e69e143959f95d3e75d921b7f057fed49e702` | SEMANTIC_PRESERVING_MARKDOWN_BREAK_NORMALIZATION |
| `exam/templates/reports/reportExam01.html` | `eef4e20533eab7d6d36895e56c485dbcfaaa77b4c4eda8efe720e7a38130c728` | `9c629077b6e400a44acc361857780304e5a83290816f2483f128f8d9b69a9517` | SEMANTIC_NEUTRAL_WHITESPACE |
| `exam/templates/stream/streamExam.html` | `4f5577a788b5e2edd35a67f8c164dd1cefc575d933cc71ce5070cb883a6ccc01` | `9fd78355d40c01613fa4cc395fddc293b568d97b186145845a391d421970499c` | SEMANTIC_NEUTRAL_WHITESPACE |
| `user/templates/home.html` | `8ffe9370913d776cdba55725a421a2d734d22536e721771d63b9443536ae2e21` | `87dd549f345155f0f8b1975861e17d64d0fcaf6e9fb2697e6162636705c51e21` | SEMANTIC_NEUTRAL_WHITESPACE |

Las huellas de los cuatro manifiestos actualizados y del frontend/dist construido
se registran solo externamente tras materializar y validar el nuevo índice.
frontend/dist permanece fuera del RC. No se reutiliza como prueba suficiente el
build ni las suites del árbol anterior. La remediación histórica de secretos,
rotación externa y aceptación productiva permanecen pendientes.

---

## Registro histórico conservado íntegramente

# Phase 12A — Release artifact decision supplement

Fecha: 2026-09-06. Este suplemento es el estado VIGENTE de composición.
El registro íntegro de Phase 12 debajo conserva sus observaciones de 2026-09-05;
sus estados bloqueados, tiempos y «esta ejecución» se refieren exclusivamente
a aquella ejecución, no a Phase 12A.

OWNER_COMPOSITION_DECISION=APPROVED.
SAFE_RELEASE_COMPOSITION=YES.
RC_HOLD=0.
UNKNOWN_OWNER_DECISIONS=0.
RELEASE_SHA=NOT_YET_CREATED.
COMMIT_PLAN=READY_FOR_STAGING_APPROVAL.
STAGED_CANDIDATE_VALIDATION=NOT_YET_EXECUTED.
READY_FOR_PRODUCTION=NO.

Las 12 versiones mixtas, dos eliminaciones y favicon quedan aprobados según
04_OWNER_RC_DECISIONS.md. Las 13 huellas y las dos ausencias coinciden con Phase 12.
No se reasigna autoría histórica ni se cambia funcionalidad. Las huellas de
requirements, frontend, migraciones y limiter del registro inferior siguen
coincidiendo con los archivos actuales; no hubo edición de código/config/tests.

515 acciones aprobadas (512 archivos presentes + 3 eliminaciones), más 96 paths
base sin cambios, forman 608 archivos en el árbol proyectado. 114 entradas
rastreadas quedan excluidas: 91 cachés/metadata, SQLite y 22 media redactados.
Su retirada futura SOLO del índice está aprobada en principio, pero NO ejecutada.
Los 42 RC_EXCLUDE del diff son subconjunto de esas 114; no se suman otra vez.
El documento 01 contiene las listas exactas; el 02, la transacción futura.

Phase 12A no vuelve a ejecutar tests, builds, auditorías ni conexiones PostgreSQL.
Los PASS backend 388 / frontend 146 del registro inferior NO son resultados
del futuro índice. En el siguiente paso autorizado se materializará ese índice
en un temporal, instalará desde locks y validará allí antes de pedir commit.
No existe todavía release commit, tag, archive, imagen ni artefacto publicado.

HEAD sigue c45f19188b3b990dd2fb39a9387204199d6cf261; staged paths=0.
Solo se modifican 01/02/03 y se crea 04; 00_PRE_ACTION_BASELINE permanece intacto.
Datos/schema diagnosysdb, SQLite y media real: 0 escrituras.
SQLite conserva su hash; media conserva metadata de 487 archivos sin abrirlos.
Los hashes históricos de contenido media y PostgreSQL NO se recalcularon aquí.

NEXT_REQUIRED_USER_ACTION=APPROVE_RC_STAGING_AND_INDEX_CLEANUP.
RELEASE_COMMIT=NOT_YET_AUTHORIZED.
Sin autorización para tag/push/rewrite/rotación externa/DNS/TLS/deployment.

---

## Registro histórico íntegro de Phase 12 — 2026-09-05

El estado histórico SAFE_RELEASE_COMPOSITION=NO que sigue quedó superado SOLO
en composición por el suplemento anterior. No borrar ni interpretar como nuevos
los resultados de la ejecución anterior. Sus propuestas de hunks quedan sustituidas
por staging de archivos COMPLETOS en el plan vigente.

# Phase 12 — Release artifact manifest (baseline, no RC aprobado)

Fecha: 2026-09-05. `RELEASE_ARTIFACT_STATUS = BASELINE_FINGERPRINTED_ONLY`.
`SAFE_RELEASE_COMPOSITION = NO`; `RELEASE_CANDIDATE_REVIEW_REQUIRED`.
Gate 3 requiere decisión del propietario; este documento conserva datos ya medidos
para el handoff y no habilita Gate 4, Gate 6 ni despliegue. No se creó commit/tag,
archive, imagen de aplicación ni artifact registry entry.

## Identidad y plataforma comprobada localmente

| Campo | Valor observado / límite |
| --- | --- |
| Git branch / HEAD | main / c45f19188b3b990dd2fb39a9387204199d6cf261 |
| Python | 3.13.15; .venv-phase5-verify |
| Django | 5.2.17 |
| DRF | 3.18.0 |
| PostgreSQL | 17.11 (Homebrew), localhost:5434; referencia local PostgreSQL-only |
| PostgreSQL producción target | Instancia real/valores pendientes; 17.11 es referencia observada, no aceptación externa |
| Channels / Daphne | 4.3.2 / 4.2.3 |
| PDF reportlab / xhtml2pdf | 4.4.10 / 0.2.17 |
| Node / npm | 24.20.0 / 11.19.0 |
| React / React DOM | 19.2.8 / 19.2.8 |
| React Router / TanStack Query | 8.3.1 / 5.102.8 |
| TypeScript / Vite | 6.0.3 / 8.2.2 |
| Nginx del gate local | 1.30.4; imagen preaprovisionada con digest inferior |

Nginx: `nginx@sha256:dc5069ad14f19660b141b21236140b91656bf89bbc3e2417c70ae650cd66104c`.
No se instaló/actualizó plataforma ni dependencia en esta ejecución. Versiones
leídas de los ejecutables/distribuciones locales y del package.json, no una
recomendación de versiones «latest». El Node de prueba vive en /tmp y se excluye
siempre de Git. Producción requiere aprovisionamiento explícito y gates externos.

## Requirements y frontend: SHA-256

| Path | SHA-256 |
| --- | --- |
| `requirements.txt` | `7f0ede8f86de273980eb9064381dde9d2d9fd5f73b818b02325d1f017a4cbce3` |
| `frontend/package-lock.json` | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` |
| `frontend/package.json` | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` |
| `requirements/baseline.lock.txt` | `239f2830ecf317f8dc902c08d8c4c21a140f1ddaabe74dc32891036b146394a0` |
| `requirements/phase4.lock.txt` | `4c8f7a660ca56365b566da3b03e2766de0b56b2f348e8b055b769679a07bbee1` |
| `requirements/phase5.lock.txt` | `894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29` |
| `requirements/runtime.txt` | `5168ad6009a793e1e05cf2df8ce925db0c9c12153e9379a74a4281b8338b7de1` |
| `requirements/test.txt` | `71e14cd63b7c85ee6b28f1b4ad9abe27cb420b5b8b61592a27a7daead82ec28e` |

El entrypoint activo es requirements.txt → requirements/runtime.txt, con constraint
phase5.lock.txt (57 pins). requirements/test.txt añade herramientas de prueba.
baseline.lock.txt y phase4.lock.txt son SOLO evidencia histórica: no instalarlos
como runtime actual. frontend/package-lock.json debe consumirse con npm ci; no
reconstruirlo mediante upgrade/audit fix. No se ejecutó npm ci ni nueva instalación
Phase 12: las pruebas actuales usan el entorno existente validado y el lock sin cambios.

## Nueve migraciones históricas protegidas + migración de auditoría

Las nueve primeras siguen físicamente UNTRACKED, aunque comprobadas desde fases
anteriores: READY_TO_VERSION no significa ya committed. Se incluyen por path,
sin regenerarlas ni modificar models. La décima es la adición Phase 9.

| Path | SHA-256 actual = esperado | Comparación |
| --- | --- | --- |
| `company/migrations/0027_company_custom_signature_text_and_more.py` | `c6b49f583348f6a54cd407639c472d58bbe64945716b8d9cbe3621cfcb3138d8` | PASS |
| `exam/migrations/0003_typeexam_type_exam_url.py` | `c645a3fb426a08fb120d0647f1ca8dfb87e5ddcda6248f45a77207895d717534` | PASS |
| `exam/migrations/0004_alter_typeexam_type_exam_url.py` | `5a3b861e9805beef7f556b2ed78c3cf3c1d9589f4b212cbdda93e74127200627` | PASS |
| `patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py` | `5f70d6be34a9ea3a66a581c7d990af94e1cac506c80eec3ba3efe9defb53de67` | PASS |
| `patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | `3d1f29604083bb8cf2018bf10c556962ed7e439d12b3e661b2dd369cb2bc9154` | PASS |
| `patient/migrations/0018_alter_examsample_url_folder_sample.py` | `faeec60ea9215233d878a926b562a833d183a10a7dcb6dc8d822feb917a2847d` | PASS |
| `patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | `1b25a6a7d77365950bdbfc54cbaf268bfd7826ba46932b81efa36951fa2b2cb1` | PASS |
| `patient/migrations/0020_alter_examsample_sample_url_and_more.py` | `fb15e1b95ed621338cd2f0ea56ff196882a5ea4986edf6fd8e8d1f86def67704` | PASS |
| `patient/migrations/0021_patientexam_additional_procedures_and_more.py` | `9c071cf98c9d5e3b1f24071230e1116752efe4500e85befce9ca898c720860ad` | PASS |
| `security_audit/migrations/0001_initial.py` | `9e0f1924f4857a4f9e22e0874bcbf934a39aee9a0437e8f269d223772f771800` | PASS |

No nuevas migraciones ni escrituras a schema runtime. La migración fresca del
gate usa exclusivamente test_diagnosys_phase9_fresh, tras rechazar un DB preexistente;
se elimina únicamente el DB creado por esa ejecución. La suite usa su base aislada
test_diagnosys_phase2. SQLite no participa en migraciones ni tests.

## Otras huellas protegidas

| Path | SHA-256 |
| --- | --- |
| `security_audit/rate_limits.py` | `c80d26e8356679599865522c25d9baea6fd19bb16aa17397efc46fb8a50f19f0` |
| `tests/rate_limit/conftest.py` | `805733e7aad212b5f6994152fd90a359595c80248b5d33e63c97b4324ba8ec2a` |
| `tests/rate_limit/test_clock_boundaries.py` | `8fac56728d69c3e7de8185782e718a70932021e39927793410af165b48e845cf` |
| `tests/rate_limit/test_endpoint_limits.py` | `be15783c22cdd85e4b379380e6e5aa8ae5a12c7a311a2e7520844f6790b6bff0` |
| `tests/rate_limit/test_rate_limit.py` | `4a5bbe8c6190ca61d86c88a30ef9b773f35866f0a950a93de472897741f116c4` |
| `security_audit/models.py` | `65928184dfc92e058929a650182688e7ccd1a3bf06e6a8073ae7b5c93a4d1089` |

304 huellas de código/env del cierre Phase 11 coinciden al iniciar Phase 12.
El inventario adicional de 575 archivos de fuente/config/documentación previa
permanece idéntico; la lista por archivo actual (incluidos hashes de los 15 retenidos)
está en 01_RELEASE_CANDIDATE_FILE_MANIFEST. Los únicos archivos nuevos propios
son los cuatro documentos de esta fase. Los documentos no llevan hashes
circulares de sí mismos; el futuro commit/registro de release deberá fijarlos.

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

## Frontend: artefactos esperados y reconstruidos

El nuevo npm run build produjo exactamente los mismos hashes que la captura
anterior al build. Son derivados locales ignorados, NO archivos a añadir a Git.

| Path local | Bytes | SHA-256 |
| --- | ---: | --- |
| `frontend/dist/index.html` | 540 | `92194e924f5010358b9362719bd89eb05e6953431014816aabf8182e0c75eba4` |
| `frontend/dist/assets/index--4nObbH7.css` | 11187 | `177ad599c390174848f4ef98f29c8310fadb13039b09d9bf95dc1c7970b83db7` |
| `frontend/dist/assets/index-uG0OGCLN.js` | 359938 | `9716482f2c8150370139881c8bbb2f61e8b2ee5ce54000b2c022fec538debd66` |

Base pública /app/. Destino de referencia posterior: /srv/diagnosys/frontend/app/
y assets/. HTML no-cache; JS/CSS con nombre hash inmutables. No se copió nada a
ese destino. Los activos Django/admin/legacy se recopilan con collectstatic en
el procedimiento de despliegue aprobado, no mezclando media clínica con static.
El gate actual probó solo un proxy local con upstreams sintéticos y transporte
HTTP adaptado; no prueba una cadena TLS real, DNS, firewall externo ni usuarios
clínicos autenticados en producción.

## Composición pendiente y límites de este manifiesto

El frontend reconstruido y el baseline local están identificados, pero no hay
un árbol Git aprobado ni release SHA nuevo: HEAD todavía es el commit histórico.
Los hashes no sustituyen la revisión de los 15 RC_HOLD ni la retirada autorizada
de 114 entradas locales/sensibles del futuro árbol. No desplegar un checkout de
HEAD ni el subconjunto elegible mientras falten esas decisiones.

Toda validación de hunks seleccionados en el futuro debe corresponder al índice/
árbol aprobado, no solo al worktree actual. El número de tests y estos hashes se
deben actualizar si cambia cualquier fuente, lock, configuración o migración.
Los artefactos de datos y decisiones externas siguen en el estado preservado
documentado en 00_PRE_ACTION_BASELINE. READY_FOR_PRODUCTION=NO.
