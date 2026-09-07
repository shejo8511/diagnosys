# Matriz de migración funcional

Status values: `DISCOVERED`, `LEGACY/VERIFY`, `INCOMPLETE`. Ninguna función está migrada en esta auditoría.

| Current functionality | Current location | Technology | Target domain | Target implementation | Data involved | Dependencies | Risk | Phase | Current status |
|---|---|---|---|---|---|---|---|---|---|
| Sign in HTML | user.signin/signin.html | Django session/form | Accounts | Standard login service + hardened session | User/session | auth | HIGH | 5 | DISCOVERED |
| Sign in JSON | user.login_view | DRF ad hoc | Accounts/API | CSRF-protected session endpoint | User/session | DRF | HIGH | 10 | LEGACY/VERIFY |
| Sign out GET | user.singout | Django | Accounts | POST+CSRF logout | session | auth | MEDIUM | 5 | DISCOVERED |
| Home/dashboard | user.home/home.html | Template | Examinations web | Thin adapter + exam type query | Company/TypeExam | accounts/org | MEDIUM | 9-10 | DISCOVERED |
| Help page | user.help | Template missing | Accounts/shared | Confirm requirement or remove route | none/media path | template | LOW | 4 | INCOMPLETE |
| Province/city AJAX registration | user views/register JS | JSON/XHR | Locations | Scoped/reference endpoints | location | locations | LOW | 10 | DISCOVERED |
| Register User+Company | user.register | Form/transaction/filesystem | Accounts+Organizations | Admin use case atomic, no folder | User/Company/Membership/location/logo | storage | HIGH | 5/9 | DISCOVERED |
| Company listing/search | company.listUsers | Template/ORM | Organizations | Admin query service/API | Company/User | permissions | HIGH | 5/10 | DISCOVERED |
| Company edit | company.company_edit | Forms | Organizations | Authorized command | Company/User/logo | storage | CRITICAL | 5/9 | DISCOVERED |
| Password change | change_user_password | POST form | Accounts | Self/admin reset policy + audit | User | auth | CRITICAL | 5 | DISCOVERED |
| Membership create/list | company membership views | Forms/templates | Organizations | Admin catalog use cases | Membership | permission | MEDIUM | 9/10 | DISCOVERED |
| Country create/list | company country views | Forms/templates | Locations | Admin reference use cases | Country | permission | MEDIUM | 9/10 | DISCOVERED |
| Province create/list | company province views | Forms/templates | Locations | Validated hierarchy use cases | Province/Country | permission | MEDIUM | 9/10 | DISCOVERED |
| City create/list | company city views | Forms/templates/XHR | Locations | Validated hierarchy use cases | City/Province/Country | permission | MEDIUM | 9/10 | DISCOVERED |
| Location lookup JSON | user/company views | JsonResponse | Locations/API | One versioned endpoint set | locations | permissions/cache none | LOW | 10 | DISCOVERED |
| Company listExams stub | company.listExams/empty template | None | none | Remove after verification | none | none | LOW | 13 | INCOMPLETE |
| TypeExam create/list/edit | exam views/forms/templates | Django MVT | Examinations catalog | Capability-based admin use cases | TypeExam/logo | storage/permission | HIGH | 9/10 | DISCOVERED |
| Patient exact lookup | patient.search_patient_ajax | JsonResponse | Patients | Tenant-scoped API | Patient PHI | permission | HIGH | 5/10 | DISCOVERED |
| Patient/exam list/search | patient.listPatientExam | Template/ORM | Patients+Examinations | Scoped paginated query | PatientExam/Patient/Type | permission/indexes | HIGH | 5/9 | DISCOVERED |
| Calculate age | patient.calatorAge | Python helper | Patients | Domain value or derived display | birthday | timezone | MEDIUM | 9 | DISCOVERED |
| Create/reuse Patient | patient.createPatient | ORM helper | Patients | Transactional service + unique constraint | Patient | Company | HIGH | 6/9 | DISCOVERED |
| Create/reuse daily Exam | patient.createPatientExam | ORM helper | Examinations | Start/resume command + state | PatientExam | Patient/Type/Company | HIGH | 6/9 | DISCOVERED |
| Browser camera current | streamExam.html | getUserMedia/Canvas | Examinations frontend | Tested TS capture island | frames in browser | browser HTTPS | HIGH | 10 | DISCOVERED |
| Freeze detection | streamExam inline JS | Canvas pixel comparison | Examinations frontend | Pure/testable TS module | low-res frames | browser | MEDIUM | 10 | DISCOVERED |
| Manual capture key | streamExam inline JS | JS | Examinations frontend | Accessible explicit control + keyboard | image | capture module | MEDIUM | 10 | DISCOVERED |
| Persist capture | exam.guardar_captura/patient.savePatientImg | Pillow/base64/filesystem/ORM | Examinations | Multipart idempotent service + private storage | ExamSample/image | storage/permission | CRITICAL | 8-10 | DISCOVERED |
| Existing sample gallery | streamExam | Template/media URL | Examinations frontend | Authorized thumbnails | ExamSample/image | storage | HIGH | 8/10 | DISCOVERED |
| Select samples | exam.examsSelect | Form/ORM loops | Examinations | Full-state interpretation command | ExamSample.select | permission/version | CRITICAL | 9-10 | DISCOVERED |
| Diagnostic per sample | exam.examsSelect | Form/ORM | Examinations | Validated interpretation DTO | clinical text | audit | CRITICAL | 9-10 | DISCOVERED |
| General interpretation fields | exam.examsSelect | Form/strings | Examinations | Capability-based fields | PHI | TypeExam/audit | CRITICAL | 9-10 | DISCOVERED |
| Suggested medical text buttons | examsSelect JS | Inline JS | Examinations frontend | Configurable reviewed templates if retained | clinical template text | product validation | HIGH | 4/10 | LEGACY/VERIFY |
| Generate PDF | ReportExam01/render_to_pdf | xhtml2pdf/template/fs | Examinations reporting | Idempotent ReportGenerator + storage | all clinical/report data | images/storage | HIGH | 8-9 | DISCOVERED |
| Custom signature | Company/report template | Template | Organizations+Reporting | Authorized organization setting | signature text | report | MEDIUM | 6/9 | DISCOVERED |
| Open PDF | exam.abrir_pdf | public FileResponse | Examinations reporting | Authorized stream/signed short URL | report | storage/policy | CRITICAL | 5/8 | DISCOVERED |
| Global exam list | exam.listExams | Template/ORM | Examinations admin | Explicit platform query permission | PHI | permission | CRITICAL | 5/9 | DISCOVERED |
| Global exam detail | exam.detailExams | Template/ORM | Examinations admin | Explicit audited detail | PHI/images | permission | CRITICAL | 5/9 | DISCOVERED |
| Legacy WebSocket video | VideoConsumer/videoStream | Channels/in-memory/ws | Examinations legacy | Remove if no consumer; secure contract if retained | live frames | Channels/ASGI | HIGH | 4/13 | LEGACY/VERIFY |
| Celery debug task | exam_core.celery | Celery scaffold | none | Remove after verification | none | Celery absent | LOW | 13 | LEGACY/VERIFY |
| saveExams duplicate route | exam.urls/views | broken/sombreada | none | Remove after route characterization | none | URL resolver | LOW | 13 | INCOMPLETE |
| download_pdf helper | exam.download_pdf | filesystem | Reporting legacy | Superseded by authorized report API | report/PII path | storage | HIGH | 4/13 | LEGACY/VERIFY |
| record_diagnostic helper | exam.record_diagnostic | broken ORM assumption | Examinations legacy | Superseded by interpretation service | PHI | models | HIGH | 4/13 | LEGACY/VERIFY |
| Django admin | admin.py empty | Django admin | Platform admin | Decide/register secured models only if useful | domain data | permission/audit | MEDIUM | later | INCOMPLETE |

## Matrix gate

Cada fila debe cambiar a `CHARACTERIZED`, luego `MIGRATED`, y finalmente `LEGACY_RETIRED` solo con evidencia enlazada de tests, data validation, security validation y rollback. Las filas `LEGACY/VERIFY` requieren telemetry/search de consumidores antes de eliminación.
