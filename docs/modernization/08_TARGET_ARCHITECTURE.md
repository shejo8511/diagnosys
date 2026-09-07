# Arquitectura objetivo

## Decisión

**Monolito modular Django 5.2 LTS + DRF, PostgreSQL, storage privado y frontend server-rendered modernizado.** Un deploy, un esquema y transacciones locales, con ownership claro por dominio. No Celery, Redis, Kafka, Kubernetes ni microservicios ahora.

## Arquitectura lógica

```mermaid
flowchart TB
    subgraph Clients
      W[Web same-origin: Django templates + TS islands]
      M[Future mobile]
      X[Future trusted integrations]
    end
    subgraph App[DiagnoSys modular monolith]
      WEB[Web adapters / session + CSRF]
      API[DRF /api/v1 + OpenAPI]
      IAM[Accounts & access]
      ORG[Organizations]
      LOC[Locations]
      PAT[Patients]
      EXM[Examinations]
      STO[Storage port]
      OBS[Audit + observability]
    end
    W --> WEB
    W --> API
    M -. OAuth2/OIDC when needed .-> API
    X -. OAuth2 scopes when needed .-> API
    WEB --> IAM
    API --> IAM
    IAM --> ORG
    WEB --> PAT
    WEB --> EXM
    API --> PAT
    API --> EXM
    ORG --> LOC
    PAT --> EXM
    EXM --> STO
    IAM --> OBS
    PAT --> OBS
    EXM --> OBS
    IAM --> PG[(PostgreSQL)]
    ORG --> PG
    LOC --> PG
    PAT --> PG
    EXM --> PG
    STO --> OBJ[(Private object storage)]
```

## Módulos y ownership

```text
backend/
  config/                       # settings por entorno, urls, ASGI/WSGI
  modules/
    accounts/                   # identidad, roles, permissions, sessions
    organizations/              # Company, Membership, membership de usuarios
    locations/                  # Country, Province, City
    patients/                   # Patient y sus reglas de tenant
    examinations/               # TypeExam, Exam, Sample, capture, interpretation, report
  shared/
    audit/                      # contrato/eventos de auditoría
    observability/              # request IDs, logging, health
    storage/                    # adapters Django storage, no reglas clínicas
```

No es obligatorio mover físicamente todas las apps al inicio. Primero se hacen explícitos contratos/import rules; los movimientos se realizan solo con tests. `shared/` no debe convertirse en un `services/` genérico.

| Domain | Owns | Does not own |
|---|---|---|
| Accounts | actor, rol, permiso, sesión, login, password policy | Company profile, Patient |
| Organizations | Company, plan, membresía de usuarios, tenant context | Diagnóstico |
| Locations | catálogo geográfico y consistencia jerárquica | Company authorization |
| Patients | identidad clínica mínima, pertenencia a Company | Capturas/PDF |
| Examinations | TypeExam capabilities, Exam lifecycle, Sample, interpretación, reporte | Passwords/plan |
| Shared storage | put/open/delete, metadata técnica | deciding who may access a clinical file |

## Patrón de caso de uso

```mermaid
sequenceDiagram
    participant A as HTTP adapter
    participant P as Permission policy
    participant U as Use case service
    participant D as Domain/ORM
    participant S as Storage port
    participant E as Audit event
    A->>P: actor + action + tenant/object
    P-->>A: allow/deny
    A->>U: validated command
    U->>D: transaction/scoped query
    U->>S: file operation if required
    U->>E: append redacted event
    U-->>A: result DTO
```

Views/serializers no deben contener reglas. El permiso se valida antes de leer el objeto y otra vez dentro del servicio cuando una transición sensible lo requiera.

## Frontend/backend

- Templates Django para shell, navegación, forms CRUD y tablas.
- Módulo TypeScript aislado para cámara/canvas/upload; sin datos clínicos en storage del navegador.
- Endpoints API por casos de uso, consumidos tanto por templates/TS como por móvil futuro.
- SessionAuthentication para web same-origin, CSRF en toda escritura.
- React solo si múltiples módulos futuros requieren estado cliente complejo; la API no dependerá de esa decisión.

## Datos

- Un PostgreSQL soportado en su último minor; al ejecutar, elegir 17/18 según plataforma y compatibilidad.
- PK preservadas durante import; nuevas entidades pueden adoptar IDs opacos públicos separados del PK interno.
- Constraints de tenant/unicidad confirmados por tests.
- Migraciones Django forward-only pequeñas, con backfill separado para operaciones largas.
- Backup PITR en producción y rehearsals restaurables.

PostgreSQL mantiene cada major cinco años y recomienda el último minor: [versioning policy](https://www.postgresql.org/support/versioning/).

## Storage/media

```mermaid
flowchart LR
    EX[Examination service] --> SP[StoragePort]
    SP --> LF[Local dev adapter]
    SP --> OS[S3/R2/Azure/MinIO adapter]
    DB[(PostgreSQL)] -->|key, checksum, bytes, mime, state| EX
    U[Authorized request] --> EX
    EX -->|stream or short signed URL| U
```

- Objetos privados por defecto; nunca rutas físicas en el dominio.
- Key UUID/tenant opaque, sin nombres/identificaciones.
- Metadata: checksum, tamaño, MIME validado, dimensiones, created_at y retention state.
- Acceso solo después de policy; signed URL con TTL breve si la plataforma lo requiere.
- Escritura temporal → validación → promote; compensación para fallo DB/storage.
- Provider se decide por despliegue; el código usa Django Storage/port propio, no SDK en módulos clínicos.

## Procesamiento de imagen/IA

Actual: re-encode JPEG y detección de frame congelado; mantener dentro del módulo de exámenes, browser + servicio síncrono limitado.

```text
NOW: Browser capture -> validated upload -> private storage -> Sample metadata
LATER if measured: enqueue image/report job -> worker
FUTURE if GPU/different runtime: extraction behind ExaminationImageProcessor port
```

No se detectó TensorFlow, PyTorch, OpenCV, scikit-learn, YOLO, Transformers, ONNX, NumPy o SciPy. No se crea servicio IA.

## Asíncrono

No componente en el target inicial. El contrato de report generation debe ser idempotente para poder pasar de llamada síncrona a job sin cambiar el dominio. Se agrega queue/worker solo con SLO, retries y volumen medidos.

## Seguridad

- Deny-by-default; permisos declarativos y object-level scoping por Company.
- Roles iniciales mínimos: platform_admin, organization_admin, clinician/operator, viewer/auditor, sujetos a validación de negocio.
- Cookies Secure/HttpOnly/SameSite, HTTPS, CSRF, CSP, headers, rate limits.
- Audit events para login, acceso/edición clínica, PDF, password/role y export.
- Secret manager y settings por entorno; no secretos en repo.
- Field/data minimization; no PHI en URL, filename, log, métrica o error.

## Observabilidad

| Signal | Design |
|---|---|
| Logs | JSON estructurado, timestamp, level, service, environment, request_id; sin PHI |
| Request ID | Generado/validado en borde, devuelto en header |
| Correlation | Propagado a DB audit/storage/job futuro |
| Errors | Tracking con scrubbers y release/environment |
| Metrics | HTTP rate/latency/errors, DB pool/query, capture bytes/errors, report duration |
| `/health/live` | Proceso/event loop vivo; sin dependencias ni secretos |
| `/health/ready` | DB y storage esenciales con timeout; solo estado agregado |

## Needed now / prepare later / do not add

| Needed now | Prepare for later | Do not add yet |
|---|---|---|
| Domain modules | OAuth2/OIDC adapter | JWT propio |
| DRF `/api/v1` | Background job port | Celery/Redis |
| PostgreSQL + backup | Object provider switch | Kafka/RabbitMQ |
| Session/CSRF/RBAC | Feature flags simples | Kubernetes |
| Private storage abstraction | Mobile client | Microservices |
| pytest/CI/OpenAPI | AI processor port | GPU service |
| Audit/logging/health | OpenTelemetry if topology grows | Event sourcing/CQRS |

## Future extraction points

Solo extraer cuando haya escala o ciclo independiente:

1. Inferencia IA/GPU con runtime/hardware separado.
2. Procesamiento de imagen muy pesado o de larga duración.
3. Reporting masivo con SLA/escala independiente.
4. Notificaciones multicanal con reintentos/proveedores múltiples.

La extracción debe conservar API/event contract probado; hasta entonces son módulos internos.
