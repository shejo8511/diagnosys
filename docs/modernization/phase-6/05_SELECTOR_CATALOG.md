# Phase 6 selector catalog

Every selector below has a current consumer. Authorization querysets remain in
the existing policy modules; selectors compose those policies with use-case
filters and relation loading.

| Domain | Function | Authorized | Tenant scoped | Related-object optimization | Used by |
| --- | --- | --- | --- | --- | --- |
| Company | `company_for_actor(actor)` | Yes | Yes; own/manageable company | User, membership, country, province and city via `select_related` | home/list context, patient/exam adapters and exam services |
| Company | `get_company_for_actor(actor, company_id)` | Yes | Yes | same company relation graph via `select_related` | company-edit adapter |
| Company | `manageable_companies(actor, search_term)` | Yes | Yes; superuser scope preserved by policy | linked User via `select_related` | company list/search adapter |
| Company / Identity | `get_manageable_user(actor, user_id)` | Yes | Yes | none required for credential update | password adapter |
| Company | `company_location_options(company)` | caller supplies an already authorized Company | indirect | separate enabled country/province/city querysets; no row graph traversal | company-edit adapter |
| Patient | `find_patient_by_identification(actor, identification)` | Yes | Yes | Company via `select_related` | patient AJAX lookup |
| Patient / Exam | `patient_exams_for_actor(actor, search_term)` | Yes | Yes | Patient, Company and TypeExam via `select_related` | patient exam list/search adapter |
| Exam catalog | `enabled_exam_types()` | catalog read; authenticated adapter protects current route | No tenant ownership in existing model | none required | exam list adapter |
| Exam catalog | `get_exam_type(type_exam_id)` | global existing catalog rule | No tenant ownership in existing model | none required | exam services |
| Exam | `exams_for_actor(actor)` | Yes | Yes | Company, Patient and TypeExam via `select_related` | derived exam selectors/services |
| Exam | `enabled_exams_for_actor(actor)` | Yes | Yes | inherited optimized graph | exam list adapter |
| Exam | `get_exam_for_actor(actor, exam_id)` | Yes | Yes | inherited optimized graph | exam detail, report/capture/sample services and PDF adapter |
| Exam / Sample | `samples_for_exam(actor, exam)` | Yes | Yes, additionally filtered to authorized exam | Patient, PatientExam, Company and TypeExam via `select_related` | exam detail/session, sample selection, capture and reporting |

Query-count regression tests assert a single query when the company list
accesses its linked user and a single query per exam/sample list when key
relations are accessed. No selector contains ORM or filesystem mutation calls.

`SELECTOR_CATALOG_STATUS = PASS`
