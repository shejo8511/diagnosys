# Phase 8B strangler status

| UI area | Owner after Phase 8B |
| --- | --- |
| Patient List | `REACT` |
| Patient Detail | `REACT` |
| Exam List | `REACT` |
| Exam Detail | `REACT` |
| Patient Create | `LEGACY` |
| Patient Update | `LEGACY` |
| Exam Create/start | `LEGACY` |
| Sample mutation | `LEGACY` |
| Capture | `LEGACY` |
| Reporting/PDF | `LEGACY` |
| Clinical media | `LEGACY` |
| WebSocket UI | `LEGACY` |

No Django template was removed. Legacy Exam templates and routes continue to
own start/create, Sample operations, capture, reporting, protected media, and
other actions. Backend characterization and WebSocket tests pass, so
`LEGACY_EXAM_WORKFLOWS = WORKING`.

The Phase 8 map at `docs/modernization/phase-8/04_FRONTEND_STRANGLER_MAP.md`
has been updated with the same ownership boundary.

`DJANGO_TEMPLATES_REMOVED = 0`

`STRANGLER_STATUS = PASS`
