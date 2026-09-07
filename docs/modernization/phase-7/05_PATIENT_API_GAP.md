# Phase 7 Patient API readiness gap

Phase 6 classified Patient as partial because tenant list/detail API selectors
did not yet exist and no supported Patient-update business use case was found.
Patient creation itself was already HTTP-free.

| Issue | Classification | Minimum Phase 7 resolution |
| --- | --- | --- |
| patient HTML list is exam-oriented and paginated in a view | `HTTP_PRESENTATION_ONLY` | add consumed Patient list/detail selectors over `patients_accessible_by` |
| AJAX lookup returns a view-specific JSON projection | `HTTP_PRESENTATION_ONLY` | retain it; API uses the selector/model serializer adapter |
| creation compatibility helper lives in `patient.views` | `LEGACY_HELPER_ONLY` | API calls `get_or_create_patient` directly |
| Company association | `AUTHORIZATION_DEPENDENCY` | derive current Company server-side and recheck inside existing service |
| separate Patient update | `OTHER` | no real current supported use case; do not invent PATCH semantics |
| Django form dependency | `FORM_DEPENDENCY` | none in the extracted create service; serializer validates transport fields |
| missing write service | `SERVICE_EXTRACTION_NEEDED` | none for list/detail/create; update remains intentionally unimplemented |

The minimal useful Phase 7 contract is authorized paginated list, authorized
detail, and tenant-derived get-or-create. DELETE and arbitrary generic update
are absent. This resolves API readiness for the implemented Patient use cases
without changing models, uniqueness behavior or clinical rules.

`PATIENT_API_READINESS_AFTER_MINIMUM = API_READY`
