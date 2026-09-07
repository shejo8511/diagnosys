# Phase 3B patient security

## Result

Patient access is derived from the authenticated actor's manageable Company
queryset. `patients_accessible_by(actor)` is the reusable database-backed
scope; foreign tenant patients are not returned.

## Exposed surfaces

- `search_patient_ajax` now queries the authorized Patient queryset directly.
- `listPatientExam` uses the authorized Exam queryset, which also verifies the
  linked Patient belongs to the same Company.
- `videoStream` and `streamExam` continue to derive Company from the
  authenticated user's `Company.user` relation. Submitted `company`,
  `company_id`, or `patient_id` values do not select ownership.

The application has no Patient detail/edit/delete route. `PatientForm` also
does not expose Company. Direct company reassignment is therefore not
applicable in the current HTTP surface.

## Verified behavior

- Own Patient search/list: allowed.
- Cross-tenant Patient search/list: no disclosure.
- Patient/Exam creation with foreign hidden IDs: resulting records belong only
  to the authenticated user's Company.
- Anonymous Patient endpoints: existing login redirect.
- Superuser Patient lookup: allowed platform-wide.
- Staff without superuser status: no platform-wide bypass.

No Patient model, form, migration, or business rule was changed.
