# Estrategia de pruebas

## Estado actual

Los cuatro `tests.py` solo importan `TestCase`; hay 0 casos. El entorno no tiene Django, por lo que no puede ejecutarse `manage.py check` ni la aplicación. La primera suite debe ser de caracterización con datos completamente sintéticos.

## Pirámide

| Layer | Tool | Purpose |
|---|---|---|
| Domain/unit | pytest | reglas puras, policies, paths, state transitions |
| Django integration | pytest-django | ORM, constraints, transaction, views, sessions, CSRF |
| API contract | DRF APIClient + OpenAPI validator | request/response/errors/permissions |
| Frontend | Vitest + DOM/Testing Library | módulo TS de cámara/form components |
| E2E | Playwright | browser, sesión, cámara mock, capture/report/download |
| Security | pytest/Playwright | cross-tenant, role, CSRF, upload, headers |
| Migration | PostgreSQL + copies sanitizadas | schema/data/file reconciliation |

No introducir todos los tools el primer día. Backend characterization y security tests son el gate inicial.

## Fixtures

- Empresas A y B.
- Roles: anonymous, organization user, staff sin permiso global, platform admin.
- Pacientes/exámenes/muestras sintéticos por empresa.
- Imágenes generadas pequeñas sin EXIF ni datos reales.
- PDF expected con texto ficticio.
- Storage temporal por test; nunca usar `media/` real.
- Time freezing en fecha Ecuador.

## Characterization tests críticos

### Authentication/session

| Input | Current behavior to record | Output/side effects | Expected target |
|---|---|---|---|
| Credenciales válidas HTML | sesión + redirect home | session row/cookie | Igual, cookies hardened |
| Inválidas | mensaje | no sesión | no enumeration + rate limit |
| API login | sesión DRF | 200/400 | reemplazar por login CSRF estándar |
| Logout GET | invalida | redirect | POST+CSRF |
| Anonymous protected URL | redirect/behavior por ruta | none | deny consistent |

### Authorization

Para cada endpoint parametrizar `(actor A, object A)`, `(actor A, object B)`, anonymous y admin.

| Resource | Actions |
|---|---|
| Company/User | list, edit, password change, register |
| Patient | lookup, list |
| Exam | list, detail, start, interpret |
| Sample | upload/select/diagnose/read thumbnail |
| Report | generate/read |
| Reference data | list/create/update |
| WebSocket if retained | connect/join/send/receive |

Target cross-company: 404/403 sin cambio DB/file y audit denial.

### Patient

- **Input:** identification/name/birthday/company.
- **Current:** crea si no existe por `(identification, company)`, calcula edad; reutiliza si existe.
- **DB:** Patient + audit IDs.
- **Tests:** same ID different Company, future birthday, boundary birthdays, concurrency.
- **Acceptance target:** unique/invariant enforced; no race; age semantics decidida.

### Start exam

- **Input:** patient, type, company, date.
- **Current:** crea/reutiliza uno por día.
- **Tests:** mismo/diferente día/type/company, concurrent POST, disabled type.
- **Open question:** confirmar si reutilizar el mismo día es negocio.

### Capture sample

- **Input:** JPEG synthetic, exam ID.
- **Current:** count+1, PII filename, filesystem then DB.
- **Outputs:** ExamSample + file + JSON URL + sound UI.
- **Tests:** valid JPEG, PNG policy, invalid base64, wrong MIME, huge dimensions/bytes, storage failure, DB failure, duplicate capture ID, cross-company exam.
- **Acceptance target:** idempotente, sin huérfano, key opaca, private URL.

### Freeze detection frontend

- Camera frames changing → no auto-capture.
- Black/no signal → loading state, no capture.
- Stable frame >= threshold → exactly one capture.
- Motion resumes then freezes → new capture.
- Key C → one manual capture.
- Network 4xx/5xx → error state, no success thumbnail/audio.
- Mock MediaStream/Canvas; E2E con fixture de video sintético si navegador lo permite.

### Interpretation

- **Input:** full set of sample selection/diagnostics + general fields.
- **Current side effects:** only sent selected become true; unchecked are not reset; per-row `save`; report generated.
- **Tests:** select/unselect, mismatched sample IDs, field lengths, TypeExam capabilities, concurrent version, generation failure.
- **Acceptance target:** atomic complete state, ownership verified, audit event, no partial saves.

### PDF/report

- Semantic assertions: company/patient/exam headers, selected sample order, diagnostics, conditional sections, signature fallback/custom.
- Golden visual comparison with tolerant raster diff for fixture synthetic.
- File assertions: valid PDF magic, bytes > threshold, storage key, checksum, repeat generation idempotent.
- Security: anonymous/cross-company denied; filename response contains no PHI.
- Failure: missing logo/sample, malformed image, storage unavailable, old report replacement.

### Lists/search/pagination

- Exactly tenant-scoped.
- Page contains bounded row count and stable ordering.
- Search does not expose other company.
- Query-count budgets catch N+1 (`django_assert_num_queries`).
- Missing Company association yields defined 403/onboarding, not empty/500.

### Admin/catalogs

- Only capability holders create/edit.
- Company+User registration atomic if storage/onboarding step fails.
- Location hierarchy consistent.
- Password change uses correct permission, validation, session invalidation/audit.

## Model/invariant tests

1. Unique patient per company/normalized identification.
2. Confirmed unique exam rule.
3. Sample derives tenant/patient/type from exam.
4. City country matches province country.
5. `created_at` immutable; `updated_at` advances.
6. Enabled/deleted visibility rules.
7. No clinical mutation without actor/audit.

## API contract tests

- Validate each response against OpenAPI.
- Snapshot schema and run breaking-change diff.
- Status/error code table from `11_API_CONTRACT.md`.
- CSRF required for unsafe session requests.
- Pagination/filter/sort allowlists.
- Idempotency and optimistic concurrency.
- `Cache-Control: private, no-store` for PHI.

## Migration tests

| Test | Acceptance |
|---|---|
| Fresh DB | all migrations apply from zero |
| Legacy snapshot | all migrations/import apply without manual edit |
| Row counts | exact per table/tenant |
| PK/FK | preserved/no violations |
| Hashes | password hashes preserved and sample auth succeeds |
| Sequence | next insert does not collide |
| Text/date | no truncation/encoding/timezone drift |
| Media | manifest/checksum and authorized access |
| Rollback | restore succeeds within rehearsal RTO |

## Non-functional

- Performance: list query count/latency, capture max-size memory, PDF p95, concurrent start/capture.
- Security: dependency audit, SAST, secret scan, Django deploy check, headers, file fuzz cases.
- Accessibility: keyboard, labels, errors and camera controls.
- Browser support: current Chrome/Edge/Firefox policy; camera permissions and HTTPS.

## Coverage policy

No porcentaje vacío como único gate. Requerir:

- 100% de endpoints sensibles en permission matrix;
- todos los servicios de dominio con happy/error/concurrency;
- cada bug crítico con regression test;
- branch coverage en policies y state transitions;
- E2E mínimo del flujo completo y admin/password.

## CI order

```text
format/lint/type
-> secret/dependency/SAST
-> unit
-> Django checks + migrations check
-> PostgreSQL integration + storage fake
-> API contract
-> frontend unit/build
-> Playwright
-> package immutable artifact
```
