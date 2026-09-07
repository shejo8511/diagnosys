# Phase 6 application use-case catalog

All inputs below are explicit Python values obtained after adapter/form parsing.
No service accepts `HttpRequest`, a form, `request.POST`, or `request.FILES`, and
no service returns an HTTP response.

| Use case | Domain | Service | Inputs | Output | Authorization | Transaction | Side effects | HTTP dependency | Future API reusable |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Register linked company account | Identity / Company | `company.services.register_company_account` | actor, user fields, validated company mapping, membership id | `Company` with linked User | authenticated actor required; duplicate email and company identification rejected | atomic User + Company creation | hashed credential, two DB rows, user media directory | No | Yes |
| Update company account | Company / Identity | `company.services.update_company_account` | actor, company id, validated company and user mappings | updated `Company` | company and linked user are independently re-scoped through policy | atomic Company + User update | two DB updates; uploaded logo is handled by Django field storage as before | No | Yes |
| Change managed password | Identity / Company | `company.services.change_managed_user_password` | actor, target user id, validated new password | updated User | `users_manageable_by(actor)`; self, tenant and superuser rules remain policy-owned | atomic single logical credential change | hashed password DB update | No | Yes |
| Calculate age | Patient | `patient.services.calculate_age` | birthday date or ISO date string | integer whole-year age | not protected; pure rule | none | none | No | Yes |
| Get or create tenant patient | Patient | `patient.services.get_or_create_patient` | actor, company id, identification, full name, birthday | existing or new `Patient` | company must be in `companies_manageable_by(actor)` | atomic lookup/create | possible Patient DB insert | No | Yes |
| Get or create patient exam | Exam | `exam.services.exams.get_or_create_patient_exam` | actor, patient/type/company ids, optional date | existing or new `PatientExam` | actor's own company and tenant-visible patient; relation graph is rechecked | atomic lookup/create | possible PatientExam DB insert | No | Yes |
| Start exam session | Exam | `exam.services.exams.start_exam_session` | actor, patient demographic input, exam type id | immutable `ExamSession` result | actor must have a manageable company; nested patient/exam services reauthorize | atomic orchestration, including nested savepoints | possible Patient/PatientExam inserts and legacy media-directory creation | No | Yes |
| Create coherent exam sample | Exam / Sample | `exam.services.samples.create_exam_sample` | actor, exam id, file metadata, date, optional expected relation ids | new `ExamSample` | exam is tenant-scoped; supplied patient/type/company ids must match it | atomic insert | ExamSample DB insert | No | Yes |
| Update report selection/state | Exam / Sample | `exam.services.samples.update_exam_report_state` | actor, exam id, selected ids, diagnostic map, general/narrative fields | updated `PatientExam` | exam and the complete requested sample set are authorized before any mutation | atomic multi-row update | sample selection/diagnostics and exam report fields updated | No | Yes |
| Capture exam sample | Exam / Capture | `exam.services.capture.capture_exam_sample` | actor, exam id, nested identifiers, base64 image | immutable `CaptureResult` with sample/path | exam and nested identifiers are checked before base64/Pillow processing | atomic DB boundary; explicit file cleanup on failure | JPEG write plus ExamSample insert | No | Yes |
| Generate exam report | Exam / Reporting | `exam.services.reports.generate_exam_report` | actor, username path component, exam id, injectable renderer | immutable `GeneratedReport` with bytes/name/path/exam | username must equal actor; exam and selected samples are tenant-scoped | atomic DB boundary; compensating file restore/removal on failure | template/PDF render through infrastructure, PDF write, `exam_url` update | No | Yes |

`exam.reporting.render_pdf_bytes` is domain-local infrastructure, not an
application service. It owns xhtml2pdf/template rendering and returns bytes;
HTTP response construction remains in `exam.views`.

`APPLICATION_USE_CASE_CATALOG_STATUS = PASS`
