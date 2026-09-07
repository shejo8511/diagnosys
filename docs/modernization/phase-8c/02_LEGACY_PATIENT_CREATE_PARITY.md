# Phase 8C legacy Patient Create parity

The current user-facing Patient demographics entry is embedded in the legacy
home → Exam start workflow (`user/templates/home.html` → `streamExam`). The
standalone `PatientForm` class is not used by that screen and contains a
historical client-entered age field that the current service derives.

## Field and behavior classification

| Legacy item | Current behavior | Classification | Phase 8C decision |
| --- | --- | --- | --- |
| Identification | required text; lookup key | `API_SUPPORTED` | required text, `maxLength=10` |
| Full name | required text; AJAX may fill it | `API_SUPPORTED` | required text, `maxLength=1000` |
| Birthday | required date; client max is today | `API_SUPPORTED` | required date; presentation check prevents future value |
| Age in historical `PatientForm` | not shown on current home; service derives it | `NOT_REQUIRED` | never sent |
| Exam type | starts an Exam, not Patient demographics | `LEGACY_ONLY` | stays in legacy Exam Create |
| Company | inferred from logged-in user | `NOT_REQUIRED` | informational current Company only; never editable/sent |
| CSRF hidden token | Django template protection | `PRESENTATION_ONLY` | masked token fetched through Phase 8 API helper/header |
| Identification AJAX lookup | fills existing name/birthday | `PRESENTATION_ONLY` | POST get-or-create returns existing Patient and React navigates to detail |
| “Capturar muestra” action | creates/reuses Patient and starts Exam | `LEGACY_ONLY` | stays legacy; React action is only “Guardar paciente” |

## Validation, duplicates, and navigation

Legacy inputs rely on required HTML attributes, a date maximum set by local
JavaScript, and a Company-scoped identification lookup. The React form adds
real labels and accessible field errors while keeping backend validation as
authority. It does not copy the historical 100-character `PatientForm` name
limit because the approved API contract is 1000.

The actual write service reuses an existing Patient within the current Company
and ignores replacement demographics. The API exposes this deterministically
as HTTP 200 versus 201. React preserves it and navigates to the returned
Patient Detail in both cases.

Legacy success continues into the Exam capture workflow. That redirect is not
replicated because Exam Create/capture are explicitly outside Phase 8C. The
legacy home, template, search endpoint, Exam start route, form, and capture
flow remain available and unchanged.

All essential Patient information is supported by the API. Exam type is not a
Patient field, age is server-derived, and Company is server-controlled.

`LEGACY_PARITY = PASS_FOR_PATIENT_CREATE`

`UNSUPPORTED_LEGACY_FIELDS = NONE_ESSENTIAL`

`API_CONTRACT_GAP = NONE`
