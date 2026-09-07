# Phase 6 business-rule catalog

| Rule ID | Domain | Rule | Source before | Source after | Test evidence |
| --- | --- | --- | --- | --- | --- |
| `ID-001` | Identity | passwords are stored with Django hashing, never raw | `company.views.change_user_password` | `company.services.change_managed_user_password` | direct service hash test; password security suite |
| `ID-002` | Identity / Company | ordinary users manage themselves/their tenant; superusers retain platform scope; staff alone gains no cross-tenant scope | Phase 3 authorization plus company views | `company.authorization`, rechecked by selectors/services | cross-tenant password/company service tests and security baseline |
| `ORG-001` | Company | registration rejects an existing User email or Company identification and creates one linked User/Company graph | `user.views.register` | `company.services.register_company_account` | characterization plus linked graph direct test |
| `ORG-002` | Company | Company and its linked User must both be inside the actor's management scope before a combined edit | `company.views.company_edit` | `company.services.update_company_account` | authorized two-model and foreign-denial tests |
| `PAT-001` | Patient | a patient is reused by existing `(company, identification)` behavior; otherwise age/audit/company fields are derived on creation | `patient.views.createPatient`, `calatorAge` | `patient.services.get_or_create_patient`, `calculate_age` | create/reuse and foreign-company tests |
| `EXM-001` | Exam | patient exam reuse is based on patient, type, company and local exam date | `patient.views.createPatientExam` | `exam.services.exams.get_or_create_patient_exam` | session reuse characterization/direct service test |
| `EXM-002` | Exam | company comes from authenticated actor and patient must belong to that scope; client-supplied cross-company relations are rejected | stream/patient view helpers | exam/patient services plus policies | derived-company and foreign-company security/service tests |
| `SMP-001` | Sample | Patient, TypeExam and Company relations are derived from the authorized PatientExam; optional expected identifiers must agree | `patient.views.savePatientImg`, capture view | `exam.services.samples.create_exam_sample` | capture coherence and sample relation security tests |
| `SMP-002` | Sample | the complete selected/diagnostic sample set is authorized before any row or exam is changed | `exam.views.examsSelect` plus Phase 3 hardening | `exam.services.samples.update_exam_report_state` | mixed-sample no-write test; all-or-deny security tests |
| `EXM-003` | Exam | GASTROSCOPIA/COLONOSCOPIA retain narrative fields; other types clear those fields | `exam.views.examsSelect` | `exam.services.samples.update_exam_report_state` | report-state characterization/direct tests |
| `CAP-001` | Capture | exam and nested patient/type identifiers are authorized before decoding or processing image bytes | `exam.views.guardar_captura` after Phase 3 | `exam.services.capture.capture_exam_sample` | invalid foreign capture produces no processing/media mutation |
| `CAP-002` | Capture | image naming/folder and next capture number preserve existing local-date and exam graph convention | capture view | capture service | capture characterization and structured-result test |
| `REP-001` | Reporting | report content uses only selected samples from the authorized exam | `ReportExam01.getPDF` | report service plus scoped selector | PDF/report security and service tests |
| `REP-002` | Reporting | report username/path must match actor and `exam_url` changes only for an authorized exam | Phase 3 PDF view protection | `exam.services.reports.generate_exam_report` | PDF authorization/media tests and direct service result test |
| `WS-001` | WebSocket | connection requires an authenticated actor authorized for the username room and an allowed origin | `exam.consumers`, ASGI/origin middleware | unchanged transport/policy adapter | anonymous, cross-tenant and origin hardening tests |
| `MED-001` | Clinical media | PDF/image delivery remains authorized server-side and does not become a public static bypass | protected media/PDF adapters | unchanged adapters using policies/scoped selector | clinical media/PDF security tests |

These rules describe observed application behavior. No new clinical rule,
uniqueness constraint, role, or permission was invented.

`BUSINESS_RULE_CATALOG_STATUS = PASS`
