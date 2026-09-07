# Phase 8D strangler status

| Area | Owner after Phase 8D |
| --- | --- |
| Patient List | React |
| Patient Detail | React |
| Patient Create | React |
| Patient Update | Legacy / API gap |
| Exam List | React |
| Exam Detail | React |
| Sample metadata | React, read-only |
| Clinical media view | React, read-only/on-demand |
| Exam Create | Legacy |
| Sample mutations | Legacy |
| Capture | Legacy |
| Reporting | Legacy |
| Auth | Legacy |
| WebSocket UI | Legacy |

React adds no top-level media route. The new capability is contextual to the
existing authorized Exam Detail and calls the domain resource endpoint.
Legacy capture, selection/editing, report generation/delivery, camera and
Channels workflows remain intact and linked from React.

`DJANGO_TEMPLATES_REMOVED = 0`

`LEGACY_WORKFLOWS = WORKING`

`CLINICAL_MEDIA_VIEW_OWNER = REACT`

`STRANGLER_STATUS = PASS`
