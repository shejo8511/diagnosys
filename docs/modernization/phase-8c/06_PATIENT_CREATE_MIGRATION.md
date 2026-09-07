# Phase 8C Patient Create migration

React now owns `/app/patients/new`. Patient List exposes exactly one “Nuevo
paciente” action to that route; the static route precedes and outranks
`patients/:patientId`, with a regression test proving `new` is never treated as
a Patient identifier.

The form contains only labeled identification, full-name and birthday inputs.
It displays the current Company as non-editable context and sends no Company,
User, age, enabled state, timestamp, ID, or ownership field. Cancel returns to
the migrated Patient List without a request.

The write uses `POST /api/v1/patients/` through the existing central client and
CSRF helper. Pending UI disables repeat submission. Field validation, general
server failure, CSRF denial, expired session and ambiguous network outcomes are
handled without raw response output or automatic replay. Confirmed 200/201
responses navigate to the returned Patient Detail after targeted cache work.

Patient update/delete, Exam create/update, Sample mutation, clinical media,
capture, reporting, Auth UI and WebSocket UI remain outside the slice. No
Patient backend source, Django URL/template/form, package, dependency, model or
migration was changed.

`PATIENT_CREATE_ROUTE = /app/patients/new`

`PATIENT_UPDATE_MIGRATED = NO`

`LEGACY_PATIENT_CREATE = PRESERVED`

`PATIENT_CREATE_MIGRATION_STATUS = PASS`
