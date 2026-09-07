# Phase 8C strangler status

| UI area | Owner after Phase 8C |
| --- | --- |
| Patient List | `REACT` |
| Patient Detail | `REACT` |
| Patient Create | `REACT` |
| Patient Update/delete | `LEGACY` / API gap |
| Exam List | `REACT` |
| Exam Detail | `REACT` |
| Exam Create/start | `LEGACY` |
| Sample mutation | `LEGACY` |
| Clinical media | `LEGACY` |
| Capture | `LEGACY` |
| Reporting/PDF | `LEGACY` |
| Auth UI | `LEGACY` |
| WebSocket UI | `LEGACY` |

The React Patient List is the single migrated entry point to
`/app/patients/new`. The legacy home/Patient demographic fields, AJAX lookup,
Exam-start form, Django form/template/route and capture continuation remain
available and unchanged. Backend characterization passes, so
`LEGACY_PATIENT_CREATE = WORKING`.

No Django template or form was removed. No React Edit/Delete control was
introduced. The Phase 8 strangler map carries the same ownership boundary.

`DJANGO_TEMPLATES_REMOVED = 0`

`LEGACY_FORMS_REMOVED = 0`

`STRANGLER_STATUS = PASS`
