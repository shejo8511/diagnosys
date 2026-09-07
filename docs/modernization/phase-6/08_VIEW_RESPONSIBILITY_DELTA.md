# Phase 6 view responsibility delta

Line count is context rather than a target: current view-module sizes are
`user/views.py` 261, `company/views.py` 295, `patient/views.py` 186, and
`exam/views.py` 673 lines. The relevant result is which responsibilities left
the adapters.

| Refactored adapter | Before responsibilities | After responsibilities | Service called | Selector called |
| --- | --- | --- | --- | --- |
| `user.views.register` | parse/validate forms, duplicate checks, User creation/password, Company creation, media directory, messages/render | forms, explicit cleaned-value mapping, domain-error messages and rendering | `register_company_account` | none |
| `company.views.listUsers` | superuser decision, tenant/search ORM construction, pagination/render | superuser HTTP gate, pagination/render | none | `company_for_actor`, `manageable_companies` |
| `company.views.company_edit` | scoped fetch, forms, two-model mutation, location queries, render/redirect | forms, cleaned-value mapping, render/redirect and not-found translation | `update_company_account` | `get_company_for_actor`, `company_location_options` |
| `company.views.change_user_password` | target scope, form validation, hashing/save, messages/redirect | POST/form/messages/redirect and not-found translation | `change_managed_user_password` | `get_manageable_user` |
| `patient.views.listPatientExam` | company and authorized exam query/search, pagination/render | pagination/render | none | `company_for_actor`, `patient_exams_for_actor` |
| `patient.views.search_patient_ajax` | tenant query plus JSON shaping | request parsing and JSON shaping | none | `find_patient_by_identification` |
| patient compatibility functions | age rule and direct Patient/PatientExam/ExamSample writes | backward-compatible call signature/delegation | patient/exam/sample services | none |
| `exam.views.listExams`, `detailExams` | scoped ORM queries and presentation | pagination/context/render and exception translation | none | enabled types/exams, scoped exam/samples |
| `exam.views.videoStream`, `streamExam` | patient/exam reuse, ownership, date/path and directory orchestration, render | request parsing, template context/render/redirect and safe error response | `start_exam_session` | `company_for_actor`, `samples_for_exam` |
| `exam.views.guardar_captura` | authorize, decode image, path/name, file write, sample insert, JSON | parse explicit fields, call service, map result/errors to JSON/HTTP | `capture_exam_sample` | none directly |
| `exam.views.examsSelect` | authorize sample set, mutate rows/exam fields, generate report, response/navigation | parse POST lists, call services, exception-to-404, GET context and redirect | `update_exam_report_state`, report adapter/service | `company_for_actor`, `get_exam_for_actor`, `samples_for_exam` |
| `exam.views.render_to_pdf` | template render, xhtml2pdf and HTTP response | compatibility authorization check plus HTTP response wrapper | none; byte infrastructure only | none |
| `ReportExam01.getPDF` | scoped graph queries, context, render, filesystem write, DB update and HTTP response | actor lookup, exception translation, response headers/body | `generate_exam_report` | none directly |
| `exam.views.abrir_pdf` | raw exam lookup plus delivery | authorized lookup plus delivery | none | `get_exam_for_actor` |

Views intentionally retain request parsing, Django forms, authentication
decorators, messages, pagination, redirects, templates, JSON/File/HTTP
responses, and model/domain exception translation.

`VIEW_RESPONSIBILITY_DELTA_STATUS = PASS`
