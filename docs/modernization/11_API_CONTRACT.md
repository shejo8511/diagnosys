# Contrato API futuro `/api/v1`

## Principios

- API por caso de uso, no CRUD automático de cada model.
- JSON:API no es necesario; usar JSON consistente y multipart para imágenes.
- OpenAPI generado y validado en CI; versionado en path para breaking changes.
- SessionAuthentication + CSRF para web same-origin.
- Deny-by-default y permisos de objeto por Company.
- IDs públicos opacos; durante transición pueden mapear a PK internos sin exponerlos fuera.
- Error común:

```json
{
  "error": {
    "code": "exam_not_found",
    "message": "No se encontró el recurso solicitado.",
    "request_id": "opaque-id",
    "fields": {}
  }
}
```

No distinguir 403/404 cuando la diferencia revele existencia cross-tenant; policy decidirá.

## Resumen de endpoints

| Method | Path | Purpose | Auth/permission |
|---|---|---|---|
| POST | `/api/v1/session/login` | Crear sesión web | CSRF pre-login, anonymous |
| POST | `/api/v1/session/logout` | Invalidar sesión | Session + CSRF |
| GET | `/api/v1/me` | Actor, empresa y capabilities | Authenticated |
| GET | `/api/v1/exam-types` | Tipos habilitados/capabilities | Authenticated |
| GET | `/api/v1/patients/lookup` | Buscar exacto dentro del tenant | `patients.view` |
| POST | `/api/v1/exams` | Crear/reanudar examen según regla | `exams.create` |
| GET | `/api/v1/exams` | Lista scoped/paginada | `exams.view` |
| GET | `/api/v1/exams/{exam_id}` | Detalle de workflow | Object `exams.view` |
| POST | `/api/v1/exams/{exam_id}/samples` | Subir captura | Object `samples.create` |
| PATCH | `/api/v1/exams/{exam_id}/interpretation` | Selección y diagnóstico | Object `exams.interpret` |
| POST | `/api/v1/exams/{exam_id}/report` | Generar/regenerar informe | Object `reports.generate` |
| GET | `/api/v1/exams/{exam_id}/report` | Descargar/stream privado | Object `reports.view` |
| GET | `/api/v1/admin/organizations` | Lista administrativa | `organizations.list_all` |
| POST | `/api/v1/admin/organizations` | Alta User+Company transaccional | `organizations.create` |
| PATCH | `/api/v1/admin/organizations/{id}` | Editar campos permitidos | `organizations.change` |
| POST | `/api/v1/admin/users/{id}/password-reset` | Iniciar reset, no recibir password arbitrario | `users.reset_password` |
| GET/POST/PATCH | `/api/v1/admin/reference/*` | Catálogos explícitos | `reference.manage` |

## Session

### POST `/session/login`

| Field | Contract |
|---|---|
| Request | `{username, password}`; token CSRF obtenido de página/bootstrap endpoint |
| Response | `200 {user, organization, capabilities}` + session cookie rotada |
| Validation | strings limitados; nunca loggear password |
| Errors | `invalid_credentials`, `rate_limited`, `account_disabled` con mensaje no enumerable |
| Status | 200, 400, 403, 429 |
| Side effects | session/audit login success/failure redacted |

### POST `/session/logout`

- Request vacío + CSRF.
- 204 e invalida sesión server-side.
- Idempotente: 204 aun si ya fue invalidada según política.

### GET `/me`

- Response: ID opaco, display name, organization ID/name mínimo, roles/capabilities; no password flags internos.
- 200/401.

## Patients

### GET `/patients/lookup?identification=...`

- **Purpose:** autocomplete exacto dentro de la empresa del actor.
- **Request:** identification normalizada; no búsqueda global.
- **Response:** `200 {found, patient?: {id, full_name, birthday}}`.
- **Validation:** formato/longitud por tipo de identificación.
- **Errors:** 400 invalid, 429 abuse; cross-tenant se comporta como not found.
- **Caching:** `private, no-store`.

No exponer búsqueda parcial pública. El listado completo de pacientes se agrega solo cuando exista un caso real.

## Examinations

### POST `/exams`

Request conceptual:

```json
{
  "patient": {
    "identification": "synthetic",
    "full_name": "Synthetic Patient",
    "birthday": "2000-01-01"
  },
  "exam_type_id": "opaque-id",
  "idempotency_key": "client-generated-uuid"
}
```

| Concern | Contract |
|---|---|
| Purpose | Crear/reutilizar patient y crear/reanudar exam según regla confirmada |
| Permission | actor pertenece a Company y `exams.create` |
| Validation | birthday no futura; type enabled; identifiers; idempotency |
| Response | 201 nuevo o 200 reanudado `{exam_id,status,patient,exam_type}` |
| Errors | invalid_patient, exam_type_disabled, conflict, rate_limited |
| Status | 200, 201, 400, 403/404, 409, 429 |
| Transaction | Patient/Exam atómicos; audit después de commit |

### GET `/exams`

- Filters permitidos: `date_from`, `date_to`, `exam_type_id`, `status`, `search`.
- Sorting allowlist: `-created_at`, `date_exam`, `patient_name` si se soporta.
- Cursor pagination preferida al crecer; inicialmente page-number estable con `page_size<=100`.
- Siempre `company_id=actor.company_id`, salvo permiso platform explícito y auditado.
- Response excluye diagnóstico completo e imágenes; summary mínimo.

### GET `/exams/{exam_id}`

- Detalle con paciente mínimo, exam type/capabilities, status, interpretation fields y samples metadata/authorized thumbnail URLs.
- ETag/version para evitar lost updates.
- 200, 401, 404.

## Samples

### POST `/exams/{exam_id}/samples`

| Concern | Contract |
|---|---|
| Content-Type | `multipart/form-data`; no base64 en JSON |
| Fields | `file`, `capture_id` UUID, optional client timestamp |
| Permission | exam scoped + status allows capture |
| Validation | JPEG/PNG allowlist, magic bytes, max bytes/pixels, decode+reencode, quota |
| Response | 201 `{sample_id, thumbnail_url, checksum, created_at}` |
| Idempotency | unique `(exam, capture_id)` devuelve mismo resultado |
| Errors | unsupported_media, too_large, invalid_image, quota, exam_closed |
| Status | 201, 400, 404, 409, 413, 415, 429 |
| Side effects | temporary upload → validated private object → DB metadata; compensation on failure |

Nunca aceptar patient/company/type IDs redundantes: se derivan del exam autorizado.

## Interpretation

### PATCH `/exams/{exam_id}/interpretation`

```json
{
  "version": 3,
  "samples": [
    {"id": "opaque-sample", "selected": true, "diagnostic": "synthetic"}
  ],
  "general_diagnostic": "synthetic",
  "exam_reason": "synthetic",
  "results": "synthetic",
  "additional_procedures": "synthetic"
}
```

- Sample IDs deben pertenecer al exam; el payload representa estado completo y permite desmarcar.
- Fields adicionales se validan por capabilities de TypeExam, no por nombre.
- Optimistic lock con `version`; 409 si está desactualizada.
- 200 devuelve versión/status; 400/404/409/422.
- Audit guarda quién/cuándo/qué campos cambiaron, no texto clínico en log operacional.

## Reports

### POST `/exams/{exam_id}/report`

- Genera de forma idempotente desde una snapshot/version de interpretación.
- Inicial: 201/200 con `{report_id,status:"ready",version}`.
- Si después se vuelve background: 202 `{report_id,status:"queued"}` sin cambiar contrato semántico.
- Errors: no_samples, interpretation_incomplete, generation_failed; 400/409/422/500.

### GET `/exams/{exam_id}/report`

- Permission object-level y audit de acceso.
- 200 stream `application/pdf`, `Content-Disposition` seguro, `Cache-Control: private, no-store`.
- Alternativa storage: 302/JSON con signed URL muy breve solo tras policy.
- 404 para missing/cross-tenant, 409 si aún no ready.

## Admin

Los endpoints administrativos usan serializers separados de los clínicos, permisos de plataforma y audit. La creación de Company valida User+Membership+location en una transacción y no crea carpetas por username. El reset de contraseña debe emitir un flujo seguro o cambio administrativo auditado con reautenticación/MFA futura; nunca basta un ID en path.

## Versionado y deprecación

- Breaking changes: `/api/v2`; cambios aditivos permanecen v1.
- Headers de deprecación y sunset con al menos un ciclo de cliente.
- OpenAPI se versiona como artefacto; contract diff bloquea breaking changes involuntarios.
- No exponer models completos: DTOs permiten cambiar esquema interno.

## Controles comunes

| Control | Rule |
|---|---|
| Authentication | Session+CSRF web; OAuth2/OIDC solo para cliente externo real |
| Authorization | capability + object/tenant policy |
| Rate limit | login, lookup, upload, report más estrictos |
| Idempotency | create exam, sample upload, report |
| Concurrency | version/ETag en interpretación |
| Pagination | bounded y orden estable |
| Filtering/sorting | allowlists, nunca field arbitrario |
| Errors | código estable + request ID, sin stack/PHI |
| Observability | timing/status/bytes, sin contenido clínico |
| Schema | OpenAPI + examples sintéticos + contract tests |
