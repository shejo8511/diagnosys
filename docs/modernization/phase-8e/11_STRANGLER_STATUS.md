# Phase 8E strangler status

| Area | Owner after Phase 8E |
| --- | --- |
| Patient list/detail/create | React |
| Patient update | legacy |
| Exam list/detail | React |
| Sample metadata | React |
| clinical media view | React |
| existing report-file view | React |
| report generation/state mutation | legacy |
| Exam create | legacy |
| Sample mutations | legacy |
| capture | legacy |
| auth UI | legacy |
| WebSocket UI | legacy |

The ownership map now separates report viewing from report generation. React
owns only an authenticated read of an existing PDF. The classic application
continues to own all reporting writes and remains linked from Exam Detail.
Zero Django templates, classic routes, Channels consumers or legacy report
services were removed.

`REPORT_FILE_VIEW = REACT`

`REPORT_GENERATION = LEGACY`

`DJANGO_TEMPLATES_REMOVED = 0`

`LEGACY_REPORT_GENERATION = WORKING`

`STRANGLER_STATUS = PASS`
