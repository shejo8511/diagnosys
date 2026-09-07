# Phase 8B Exam Detail migration

React now owns `/app/exams/:examId` and calls only
`GET /api/v1/exams/{exam_id}/`. The router parameter must be a positive integer;
malformed identifiers render a local error without an API request.

## Implemented read-only sections

- Exam type, date, active state, Patient name and identification;
- clinical reason, general diagnosis, results and additional procedures;
- nested Sample name, date, report-selection state and diagnosis;
- safe link to the already migrated Patient Detail;
- same-origin link to the inspected Django detail/workflow route.

Loading, sanitized network/server errors, non-enumerating 404, and successful
data states are tested. Text is rendered through React escaping; no unsafe HTML
or arbitrary navigation URL is accepted.

Sample images are intentionally deferred. The frontend neither types nor uses
`image_url`, and it does not call protected media endpoints. Reporting actions,
PDF viewing, capture, camera/canvas/base64, Sample mutation, Exam update, and
Exam create remain legacy.

`EXAM_DETAIL_ROUTE = /app/exams/:examId`

`SAMPLE_METADATA = READ_ONLY_REACT`

`SAMPLE_IMAGE_UI = DEFERRED`

`EXAM_DETAIL_MIGRATION_STATUS = PASS`
