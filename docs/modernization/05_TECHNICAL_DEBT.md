# Deuda técnica

## Criterio

- **MUST_FIX_BEFORE_MIGRATION:** impide establecer una baseline segura o preservar datos.
- **FIX_DURING_MIGRATION:** debe resolverse al extraer el dominio correspondiente.
- **CAN_WAIT:** no bloquea seguridad/paridad.
- **DO_NOT_FIX:** eliminar después de confirmar que está muerto; no invertir en rehabilitarlo.

## Critical

| Problem | Location | Impact/risk | Recommendation | Timing |
|---|---|---|---|---|
| Autorización/tenant rota | company/exam views | Toma de cuentas y PHI cross-company | Policy central + scoped querysets + tests | MUST_FIX_BEFORE_MIGRATION |
| PDF público/path manual | `exam.views.abrir_pdf` | Exfiltración clínica/path traversal | Storage autorizado y nombres opacos | MUST_FIX_BEFORE_MIGRATION |
| Secretos/SQLite/media en Git | settings, repo/history | Compromiso y exposición persistente | Rotación, backup, dejar tracking, plan de historia | MUST_FIX_BEFORE_MIGRATION |
| Fuente de verdad y esquema ambiguos | PostgreSQL inaccesible, SQLite/migraciones | Pérdida/corrupción al migrar | Reconciliación formal y rehearsal | MUST_FIX_BEFORE_MIGRATION |
| Entorno no reproducible | requirements/.venv | Aplicación no arranca ni se prueba | Rebuild de lock mínimo desde imports reales | MUST_FIX_BEFORE_MIGRATION |
| Cero characterization tests | tests.py | Pérdida funcional silenciosa | Tests del flujo clínico y permisos | MUST_FIX_BEFORE_MIGRATION |

## High

| Problem | Location | Impact/risk | Recommendation | Timing |
|---|---|---|---|---|
| God view | `exam/views.py` 926 líneas | Acoplamiento/cambios peligrosos | Application services por caso de uso | FIX_DURING_MIGRATION |
| CSRF exempt generalizado | company/exam views | Escrituras forzadas | Restaurar CSRF tras tests | MUST_FIX_BEFORE_MIGRATION |
| Filesystem y DB no atómicos | captura/PDF/registro | Huérfanos y referencias rotas | Staging, on_commit, compensación idempotente | FIX_DURING_MIGRATION |
| Paths con PII y no portables | settings/exam views/DB | Privacidad y migración frágil | Keys UUID y storage abstraction | FIX_DURING_MIGRATION |
| Drift de migraciones sin seguimiento | 9 migrations | Deploy no determinista | Validar, registrar y aplicar por rehearsal | MUST_FIX_BEFORE_MIGRATION |
| Reglas por nombre literal | `GASTROSCOPIA/COLONOSCOPIA` | Renombrar cambia negocio | Capability/config de TypeExam | FIX_DURING_MIGRATION |
| Invariantes sin constraints | Patient/PatientExam/Sample | Carreras e inconsistencia | Constraints + servicios transaccionales | FIX_DURING_MIGRATION |
| Logging con `print` y PHI | views/consumer | Data exposure sin trazabilidad | Logging estructurado/redactado | MUST_FIX_BEFORE_MIGRATION |
| Dependencias EOL/ausentes/duplicadas | requirements | CVEs y runtime roto | Direct deps + lock + audit | MUST_FIX_BEFORE_MIGRATION |
| Upload sin límites | capture/ImageFields | DoS/disco/memoria | Límites, MIME, dimensiones, cuotas | MUST_FIX_BEFORE_MIGRATION |

## Medium

| Problem | Location | Impact/risk | Recommendation | Timing |
|---|---|---|---|---|
| N+1 | listados y PDF | Latencia creciente | `select_related/prefetch_related` medido | FIX_DURING_MIGRATION |
| Paginación falsa | pacientes, membership, type exam | Carga todos los datos | Iterar `page.object_list` | FIX_DURING_MIGRATION |
| Timestamps invertidos | modelos | Auditoría no fiable | `created_at/updated_at` correctos con data migration | FIX_DURING_MIGRATION |
| Age persistida | Patient | Dato obsoleto | Calcular o fecha de referencia | FIX_DURING_MIGRATION |
| Campos tenant redundantes | ExamSample/PatientExam | Inconsistencia potencial | Agregado/validación o normalización | FIX_DURING_MIGRATION |
| Forms incompletos | Province/City | Validación confusa | Casos de uso/ModelForms coherentes | FIX_DURING_MIGRATION |
| Código duplicado de fechas | tres views | Bugs/timezone | `timezone.localdate/localtime` | FIX_DURING_MIGRATION |
| JS inline y template de 507 líneas | streamExam | Test/mantenibilidad pobres | Módulo de captura con contrato/test | FIX_DURING_MIGRATION |
| Assets antiguos/CDN | base/local jQuery | Supply-chain/CSP | Actualizar y consolidar | FIX_DURING_MIGRATION |
| Sin OpenAPI/serializers | API | Cliente móvil bloqueado | API por casos de uso + schema | FIX_DURING_MIGRATION |
| Sin CI/deploy/observabilidad | repo | Regresiones y MTTR alto | Pipeline, health, metrics, error tracking | FIX_DURING_MIGRATION |
| Soft delete incompleto | `enabled` | Datos “borrados” inconsistentes | Política y manager por dominio | CAN_WAIT, salvo requisito legal |

## Low

| Problem | Location | Impact/risk | Recommendation | Timing |
|---|---|---|---|---|
| Nombres/typos inconsistentes | `singout`, `citys`, `calatorAge` | Descubribilidad | Corregir tras compatibilidad de URLs | CAN_WAIT |
| Imports repetidos/no usados | views | Ruido | Linter y limpieza segura | CAN_WAIT |
| Admin sin modelos | admin.py | Oportunidad perdida, no requisito | Definir si el admin será herramienta interna | CAN_WAIT |
| Estilos inline/Bootstrap mixto | templates | UX/mantenibilidad | Design tokens/componentes template | CAN_WAIT |
| `.DS_Store`/pyc rastreados | Git | Ruido y conflictos | Dejar tracking de forma no destructiva | CAN_WAIT |
| Whitespace en diff | templates/views | Ruido | Formatter posterior | CAN_WAIT |

## Dead/legacy: no rehabilitar sin evidencia

| Item | Evidence | Decision |
|---|---|---|
| Celery debug task | Sin tareas, broker ni import en app init | DO_NOT_FIX; retirar más adelante |
| `company.listExams` | `pass`, template vacío | DO_NOT_FIX; confirmar y eliminar |
| `saveExams` | URL sombreada y signature incompatible | DO_NOT_FIX |
| ReportLab block viejo | Dentro de videoStream, imports comentados | DO_NOT_FIX |
| WebSocket videoStream | Home ya usa cámara browser; deps ausentes | NOT_SURE; characterization antes de retirar |
| Helpers no publicados | record/download/select diagnostic | NOT_SURE; buscar consumidores externos antes de eliminar |

## Deuda arquitectónica dominante

La corrección con mayor retorno no es cambiar framework: es convertir la pertenencia a Company y los permisos clínicos en una regla imposible de omitir. Cada caso de uso debe recibir un actor/tenant, cargar objetos scoped y emitir audit events. El ORM directo puede mantenerse; no hace falta una capa repository genérica.
