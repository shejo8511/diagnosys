# Phase 8B Patient and Exam interoperability

| Direction | Decision | Evidence |
| --- | --- | --- |
| Exam Detail → Patient Detail | `PASS` | Exam detail contract already returns `patient.id`; link uses `/patients/{id}` |
| Patient Detail → Exam List | `DEFERRED` | Exam list has only partial `search`; no exact server-side Patient filter exists |

No field was added to the backend contract for navigation. Patient Detail does
not download all Exams or misuse partial search as an exact relationship. A
future Patient→Exam link requires an explicit tenant-scoped API filter such as
an approved exact Patient identifier contract and its security tests.

The Exam detail legacy action uses the verified same-origin route
`/exam/stream/detailExams/{exam_id}/`. It does not consume a return URL from API
data and does not replace any write/media workflow.

`EXAM_TO_PATIENT_NAVIGATION = PASS`

`PATIENT_TO_EXAM_NAVIGATION = DEFERRED`

`LEGACY_EXAM_ACTION_LINKS = IMPLEMENTED`
