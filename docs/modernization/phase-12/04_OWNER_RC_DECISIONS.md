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

## OWNER_APPROVED_WHITESPACE_NORMALIZED_SNAPSHOT

La autorización explícita Phase 12D.1 sustituye SOLO los bytes normalizados de
estos cuatro snapshots íntegros. Su categoría MIXED_PROVENANCE, aprobación
anterior y autoría histórica se conservan. No se reconstruyen ni separan hunks
de negocio. Capture, cámara, temporización, comentarios, CSRF, PDF y mensajes
permanecen sin cambios de contenido funcional.

| Path | SHA-256 histórico BEFORE | SHA-256 vigente normalizado | Normalización |
| --- | --- | --- | --- |
| `company/templates/list_patient.html` | `b4b4eaee71e2f508899d5cab727f713b27871f58f0b89deb60387f43e4d8a189` | `684ff644357305e569e5e2405daa8278490bb1a759739283e67f91bd833cfa9b` | SEMANTIC_NEUTRAL_WHITESPACE |
| `exam/templates/reports/reportExam01.html` | `eef4e20533eab7d6d36895e56c485dbcfaaa77b4c4eda8efe720e7a38130c728` | `9c629077b6e400a44acc361857780304e5a83290816f2483f128f8d9b69a9517` | SEMANTIC_NEUTRAL_WHITESPACE |
| `exam/templates/stream/streamExam.html` | `4f5577a788b5e2edd35a67f8c164dd1cefc575d933cc71ce5070cb883a6ccc01` | `9fd78355d40c01613fa4cc395fddc293b568d97b186145845a391d421970499c` | SEMANTIC_NEUTRAL_WHITESPACE |
| `user/templates/home.html` | `8ffe9370913d776cdba55725a421a2d734d22536e721771d63b9443536ae2e21` | `87dd549f345155f0f8b1975861e17d64d0fcaf6e9fb2697e6162636705c51e21` | SEMANTIC_NEUTRAL_WHITESPACE |

NORMALIZATION=SEMANTIC_NEUTRAL_WHITESPACE para estos cuatro archivos.
Los otros ocho snapshots mixtos, favicon, settings y eliminaciones aprobadas
no cambian. Las seis conversiones Markdown autorizadas y sus hashes figuran en
01 y 03 como SEMANTIC_PRESERVING_MARKDOWN_BREAK_NORMALIZATION.
Las tablas de aprobación antiguas inferiores siguen siendo históricas, incluidas
sus huellas y el baseline 00; no son las huellas actuales de los paths normalizados.
La autorización no permite commit ni amplía el alcance a despliegue o secretos.

---

## Registro histórico conservado íntegramente

# Phase 12A — Owner release-candidate decisions

Fecha: 2026-09-06. Decisión explícita del propietario en la solicitud Phase 12A;
no se infiere autorización de los PASS anteriores ni del trabajo de modernización.

`PHASE_12A_STATUS = PASS`.
`OWNER_APPROVED_CURRENT_SNAPSHOTS = YES`.
`OWNER_COMPOSITION_DECISION = APPROVED`.
`OWNER_DECISIONS_MATCH_CURRENT_STATE = YES`.
`SAFE_RELEASE_COMPOSITION = YES`.
`RC_HOLD_BEFORE = 15`; `RC_HOLD_AFTER = 0`.
`UNKNOWN_OWNER_DECISIONS = 0`.
`RELEASE_SHA = NOT_YET_CREATED`.

## Doce snapshots íntegros aprobados

Cada SHA-256 coincide con el manifiesto Phase 12 previo y con el archivo actual.
La unidad de aprobación y de staging futuro es EL ARCHIVO COMPLETO, no sus hunks.
Su categoría histórica sigue siendo MIXED_PROVENANCE; su decisión actual pasa
a RC_INCLUDE_OWNER_APPROVED. No se reconstruyó ninguna versión anterior.

| Path | SHA-256 aprobado y comprobado | Validación |
| --- | --- | --- |
| `.gitignore` | `bd1e208f006a4a5069a0661a1266bfa3be6409f072ed8dbbc4f031baab6363a8` | PASS |
| `company/templates/list_patient.html` | `b4b4eaee71e2f508899d5cab727f713b27871f58f0b89deb60387f43e4d8a189` | PASS |
| `exam/consumers.py` | `6d3be74144e3b16ab1d1c0dd17c0295828cd9b7fec512a464e2880813c78f284` | PASS |
| `exam/templates/reports/reportExam01.html` | `eef4e20533eab7d6d36895e56c485dbcfaaa77b4c4eda8efe720e7a38130c728` | PASS |
| `exam/templates/stream/listExams.html` | `0514ea975be7ef97b0918d240666aabae80a5fee6f1c01becb87fc0471581687` | PASS |
| `exam/templates/stream/streamExam.html` | `4f5577a788b5e2edd35a67f8c164dd1cefc575d933cc71ce5070cb883a6ccc01` | PASS |
| `exam/views.py` | `c6e741295a9efc655b171380830ba53cf3e65a7816fb41441789599a10c86a25` | PASS |
| `exam_core/settings.py` | `313bd2600254054cb0cd46dc8a2ebbf0f8b444af2bf6df7ce971c23284c850bd` | PASS |
| `exam_core/urls.py` | `0b4cfa691c9ba7b7a921c096367d6b4c2ca03582a95989f83258534d0aa8a1f8` | PASS |
| `patient/urls.py` | `a014115484ac394e8cb27f48a163fe66e95563c4598ab69299047858b9d2d755` | PASS |
| `patient/views.py` | `699fe83e9923dda88afafcec730682800f2ad7a6062016c426aaa36dec3d7682` | PASS |
| `user/templates/home.html` | `8ffe9370913d776cdba55725a421a2d734d22536e721771d63b9443536ae2e21` | PASS |

Se conserva íntegro streamExam.html: Capture, timer/threshold/cámara, comentarios,
CSRF y mensajes neutros Phase 11; no se reactiva el script legacy comentado.
Se conserva íntegro settings.py: secrets por entorno, PostgreSQL-only,
security_audit, RequestIdMiddleware, REST_FRAMEWORK, rate limiting,
postura proxy, LANGUAGE_CODE y TIME_ZONE. No se vuelve a HEAD.
Se preserva la protección vigente de PDF, WebSocket y aislamiento entre tenants;
no se añadió csrf_exempt, logging inseguro, media pública, secreto literal ni
fallback SQLite. Ninguno de estos doce archivos fue editado en Phase 12A.

## Eliminaciones preexistentes aprobadas

| Path | Decisión | Estado verificado |
| --- | --- | --- |
| `celery.py` | RC_INCLUDE_OWNER_APPROVED_DELETION; KEEP_DELETED=YES | Ausente |
| `patient/templates/list_patient.html` | RC_INCLUDE_OWNER_APPROVED_DELETION; KEEP_DELETED=YES | Ausente |

No se restauraron. El scaffold raíz celery.py NO es exam_core/celery.py:
la segunda eliminación ya estaba incluida por la modernización documentada.
Celery permanece ausente. Hay tres eliminaciones de producto en el RC total,
pero solo estas DOS son decisiones nuevas del propietario.

## Binario aprobado

`static/favicon.ico`: RC_INCLUDE_OWNER_APPROVED_BINARY;
KEEP_CURRENT_BINARY=YES. SHA-256:
`71c6e9b371e9e52c443208d398db2472569b34a2a6397eac01d405219c7889e8`.
Coincide; no se regeneró ni editó.

## Retirada futura exclusivamente del índice

APPROVED_INDEX_ONLY_REMOVAL=114 tracked artifacts.
INDEX_REMOVAL_APPROVED=YES, EN PRINCIPIO; INDEX_REMOVAL_EXECUTED=NO.
Allowlist exacta y clases en 01_RELEASE_CANDIDATE_FILE_MANIFEST.md:
91 CACHE_METADATA + 1 SQLITE_LEGACY + 22 CLINICAL_MEDIA.
Los 114 paths coinciden con Phase 12; ninguno es fuente de producto.
Los 22 identificadores clínicos se publican redactados, nunca como filenames.

SHA-256 del conjunto privado completo:
`71610b0ea6a4129cae83940f9477d289418588949f44fde9af5b4e514eadf4ae`.
SHA-256 del conjunto privado de 22 paths media:
`e45305e31ec62c323a0800a59e6c2c1df809ea6cc0bc85728828e40c1736d257`.
Serialización: paths ordenados Unicode, UTF-8, NUL entre entradas y NUL final.
Son huellas de PATHS, no de contenido clínico. El plan 02 exige estas dos huellas
y conteos antes de resolver argumentos literales; no usa comodines ni imprime
nombres clínicos. La ejecución requiere APPROVE_RC_STAGING_AND_INDEX_CLEANUP.

PHYSICAL_LOCAL_DELETE=NO. No borrar, mover, abrir media clínica ni restaurar los
16 paths clínicos ya ausentes. Las seis copias rastreadas presentes permanecen.
db.sqlite3 sigue local, sin escrituras, como READ-ONLY LEGACY RECONCILIATION SOURCE.
SAFE_TO_REMOVE_SQLITE=NO. No migrar SQLite ni hacer reconciliación en Phase 12A.
La retirada futura del índice NO elimina los blobs sensibles de la historia.

## Revisión estática de .gitignore

LOCAL_SENSITIVE_RULES=PASS para la topología actual.
REQUIRED_SOURCE_NOT_IGNORED=PASS.
Los 607 archivos presentes al inicio + 13 probes de fuente no están ignorados;
el documento 04 se verifica al cierre. Los 24 probes locales/sensibles se ignoran.
Se comprobó con --no-index, también para archivos ya rastreados, sin crear probes.

La regla 7 migrations/* se limita a migrations/ raíz: no oculta migraciones de
company/exam/patient/security_audit ni de una app nueva. No hay fuente requerida
en migrations/ raíz; una futura topología exige revisar esta regla.
node_modules está ignorado para frontend, su ubicación actual; no se presume
regla global. El verificador del RC deniega node_modules a cualquier profundidad.
El hash aprobado de .gitignore permanece intacto; no se «arreglaron» sus reglas.

## Evidencia de preservación y alcance real

Branch main; HEAD `c45f19188b3b990dd2fb39a9387204199d6cf261`, sin cambios.
STAGED_PATHS=0. INDEX_EMPTY=YES significa diff staged vacío, NO índice sin entradas.
Huellas de lectura al inicio/cierre:

| Objeto | SHA-256 / medida |
| --- | --- |
| .git/index | `e95f3048f56d222808dad5ccbc2f4f98c1ea77cc9fdc442302d3473c03386ebe` |
| 00_PRE_ACTION_BASELINE.md | `5a7483ec7487b60959a9e1622792e93fb82afd9047042e8f13ecd510156e8973` |
| db.sqlite3, lectura binaria sin conexión SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Metadata de media, sin abrir contenido | 487 archivos; `1a007b3db9ef9f85f77cc15a22ecf48417b9cbdff00dade535bf4030d0285b08` |

Metadata media = tuplas ordenadas de path privado, size, mtime_ns e inode,
serializadas JSON compacto; los nombres solo existen en memoria y no se publican.
Esta comprobación no se presenta como nuevo hash de contenido clínico.
No hubo conexión PostgreSQL, prueba mutable, instalación ni gate de runtime.
Los 388 tests backend y 146 frontend de Phase 12 son evidencia HISTÓRICA;
el futuro índice necesita su propia validación aislada antes de pedir commit.

Únicos cambios de esta ejecución: actualización documental 01/02/03 y creación
04 en phase-12. 00 se conserva byte-idéntico; fuente, tests, locks, configuración
y migraciones no se modificaron.

DIAGNOSYSDB_DATA_WRITES=0; DIAGNOSYSDB_SCHEMA_WRITES=0;
SQLITE_WRITES=0; REAL_MEDIA_WRITES=0.
STAGING_EXECUTED=NO; INDEX_REMOVAL_EXECUTED=NO; COMMITS_CREATED=0;
TAGS_CREATED=0; PUSHES=0; HISTORY_REWRITE=0.

## Composición resuelta, autoría no reasignada

515 acciones RC_INCLUDE = 499 anteriores + 15 aprobaciones + este documento.
512 archivos presentes + 3 eliminaciones; con 96 archivos base sin diff,
el árbol proyectado contiene 608 archivos. RC_EXCLUDE son 114 entradas rastreadas
más la política de artefactos ignorados; 42 de las 114 aparecen en el diff.
UNKNOWN_OWNER_DECISIONS=0 no significa UNKNOWN_HISTORICAL_AUTHORSHIP=0.
La aprobación conserva el comportamiento integrado probado; no atribuye cambios
del propietario a la modernización ni inventa commits retrospectivos por fase.

COMMIT_PLAN=READY_FOR_STAGING_APPROVAL.
INTEGRATED_SNAPSHOT_COMMIT=RECOMMENDED:
Freeze reviewed DiagnoSys modernization release candidate.

## Límites y siguiente autorización

NEXT_REQUIRED_USER_ACTION=APPROVE_RC_STAGING_AND_INDEX_CLEANUP.
RELEASE_COMMIT=NOT_YET_AUTHORIZED.
GIT_HISTORY_REWRITE=NO; PHYSICAL_LOCAL_DELETE=NO.
Tag, push, rotación externa, DNS, TLS y deployment NO autorizados.
READY_FOR_PRODUCTION=NO. Detenerse; no continuar automáticamente.
