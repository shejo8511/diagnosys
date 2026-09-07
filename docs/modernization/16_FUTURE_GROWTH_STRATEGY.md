# Estrategia de crecimiento futuro

## Bounded contexts actuales

```mermaid
flowchart LR
    ACC[Accounts & Access] --> ORG[Organizations]
    ORG --> LOC[Locations]
    ORG --> PAT[Patients]
    PAT --> EXM[Examinations]
    EXM --> MED[Media/Reports adapter]
    ACC -. actor/audit .-> PAT
    ACC -. actor/audit .-> EXM
```

### Accounts & Access

Auth, roles/capabilities, session, password, organization membership. Debe evolucionar más allá del actual OneToOne User↔Company para permitir varios usuarios/roles por empresa sin romper usuarios existentes.

### Organizations

Company, Membership y reglas de plan. `connections` necesita definición funcional antes de enforcement.

### Locations

Country/Province/City es reference data; puede permanecer módulo interno y global.

### Patients

Identidad clínica mínima y tenant. Evitar convertirlo prematuramente en historia clínica general; nuevos módulos deben declarar qué datos del paciente necesitan.

### Examinations

TypeExam capabilities, lifecycle del examen, captura/muestras, interpretación y reportes. Es el agregado más importante y debe impedir referencias cruzadas.

## Extensión por dominio

Cada módulo nuevo debe poseer:

- modelos/migrations;
- reglas e invariantes;
- application services/casos de uso;
- API/web adapters;
- permissions/policies;
- tests y audit events;
- documentación de datos/retención;
- integration ports si aplica.

Imports permitidos:

```text
adapters -> application -> domain
application -> own models + explicit ports
domain X -X-> view/template/model internals of domain Y
```

Compartir IDs/DTOs o servicios públicos; no importar helpers de `views.py` de otra app.

## Estrategias de extensibilidad

| Area | Needed now | Prepare for later | Do not add yet |
|---|---|---|---|
| Domain modules | Límites/import rules | Package extraction | Separate services |
| API versioning | `/api/v1`, OpenAPI | deprecation/sunset | GraphQL dual API |
| DB migrations | expand/migrate/contract | online operations | sharding |
| Authorization | capabilities + object policy | OIDC scopes/ABAC where real | policy engine externo |
| Auditability | append-only security/clinical events | export/compliance reports | event sourcing |
| Feature flags | simple DB/config flag for migration | cohort rollout | flag platform complex |
| Background | idempotent service interface | queue backend | Celery/Redis/Kafka |
| Storage | private port + metadata | provider switch/tiering | multi-cloud replication |
| Integrations | per-domain ports/timeouts | webhooks/outbox | ESB/service mesh |
| Config/secrets | env validation/secret manager | rotation automation | dynamic config platform |
| Testing | characterization/security/contracts | consumer-driven contracts | massive test grid |
| Observability | logs/request ID/health/metrics | tracing when topology grows | full telemetry stack blindly |

## API/mobile readiness

Estado actual: **REQUIRES WORK**. Solo existe login DRF y JSON ad hoc. El camino:

1. Casos de uso DRF v1 con sesión para web.
2. DTOs que no exponen models ni paths.
3. OpenAPI/contract tests.
4. OAuth2/OIDC solo al aparecer app móvil/tercero.
5. Scopes y device/session revocation.

La web de templates puede consumir la misma API selectivamente; no hace falta esperar una SPA.

## AI/ML readiness

Estado actual: **REQUIRES WORK**, pero no se necesita IA ahora.

- Mantener imágenes originales/derivadas con provenance, checksum y consentimiento/retención.
- Definir `ImageProcessor` port con input object key y output estructurado/versionado.
- No enviar PHI a proveedor externo sin revisión contractual/legal.
- Modelo futuro registra versión, parámetros, confidence y human review; nunca sobrescribe diagnóstico humano silenciosamente.
- Extraer servicio solo por GPU, runtime diferente, carga independiente o aislamiento regulatorio.

## Expected bottlenecks

1. Listados sin índices/paginación real y N+1.
2. Storage local por réplica y paths no portables.
3. PDF e imagen dentro del request al crecer el tamaño.
4. OneToOne User↔Company ante nuevos roles/usuarios.
5. Reglas de examen codificadas por nombre.
6. Audit/permission inconsistente al agregar módulos.
7. Cambios de schema grandes sin CI/rehearsal.

## Scale path

```text
Single modular app + PostgreSQL + private storage
-> optimize queries/indexes and horizontal stateless app replicas
-> add background worker only for measured long jobs
-> add read replicas/cache only for measured read bottlenecks
-> extract one bounded workload only when independent scaling/runtime/team exists
```

## Microservices decision

**MICROSERVICES NOW: NO.** No hay múltiples equipos, carga alta, GPU, ciclo independiente, HA/regulatory isolation demostrados. Separarlos ahora convertiría transacciones y permisos locales en problemas distribuidos.

## Governance ligera

- ADR para cada cambio transversal.
- CODEOWNERS por dominio cuando exista equipo.
- Architecture test/import linter.
- PR checklist: tenant, permissions, audit, migration, files, rollback, observability.
- Deprecation register para legacy routes.
- Quarterly review de extraction triggers y no por tendencias.
