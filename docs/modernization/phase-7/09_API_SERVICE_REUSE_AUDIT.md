# Phase 7 API service-reuse audit

| Endpoint | Service used | Selector/policy used | Business logic duplicated | Direct ORM write in API adapter |
| --- | --- | --- | --- | --- |
| CSRF bootstrap | Django CSRF adapter behavior | public explicit exception | No | No |
| session create/delete | Django auth session adapter behavior | Django authentication | No | No |
| current user | none, representation only | authenticated request user | No | No |
| managed password | `change_managed_user_password` | `get_manageable_user` / Company policy | No | No |
| current Company GET | none, read only | `company_for_actor` | No | No |
| current Company PATCH | `update_company_account` | `company_for_actor`, `get_company_location_selection` | No | No |
| Patient list | none, read only | `patients_for_actor` / Patient policy | No | No |
| Patient detail | none, read only | `get_patient_for_actor` / Patient policy | No | No |
| Patient create | `get_or_create_patient` | `company_for_actor`, `find_patient_by_identification` | No | No |
| Exam list | none, read only | `enabled_exams_for_actor` | No | No |
| Exam detail | none, read only | `get_exam_for_actor`, `samples_for_exam` | No | No |
| Exam start | `start_exam_session` | nested Company/Patient/Exam selectors/policies | No | No |
| report/sample state | `update_exam_report_state` | service reuses scoped Exam/Sample selectors | No | No |
| capture | `capture_exam_sample` | `get_exam_for_actor`; service reauthorizes before decode | No | No |
| report generation | `generate_exam_report` | `get_exam_for_actor`; service reauthorizes | No | No |
| report PDF | none, delivery adapter | `get_exam_for_actor` | No | No |
| sample image | none, delivery adapter | `get_exam_for_actor`, `samples_for_exam` | No | No |

Simple allowlisted filtering/order/pagination, serialization, CSRF/session
orchestration, safe path resolution and exception-to-HTTP mapping remain
transport responsibilities. There is no `Model.objects.create/update/delete`
or model `save()` in an API module.

`MEANINGFUL_WRITE_ENDPOINTS_USING_SERVICES = 6/6`

`BUSINESS_LOGIC_DUPLICATED = 0`

`DIRECT_ORM_WRITES_IN_API_ADAPTERS = 0`
