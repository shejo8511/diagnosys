# Phase 8E report-view migration

## Outcome

Exam Detail now offers `Ver informe` for an already-generated clinical report.
The action mounts a route-bound viewer and only then sends
`GET /api/v1/exams/{exam_id}/report/file/`. A validated `application/pdf` Blob
is displayed by the browser's native PDF viewer in a titled iframe.

The PDF object URL is removed from the iframe and revoked when the viewer
closes, the route unmounts or another clinical resource replaces it. The
zero-GC query is then evicted. Opening a report also closes an open Sample
image, and opening a Sample image closes the report, so two sensitive clinical
Blobs are not retained concurrently.

## Preserved boundary

The React slice never calls report generation, report-state, capture or Sample
mutation endpoints. Missing, cross-tenant and inaccessible resources are
presented neutrally. No arbitrary URL, report filename or filesystem path is
accepted from UI or API data; the endpoint is constructed only from the
positive integer Exam ID.

Legacy remains the owner of report generation and state mutation. No classic
route/template was removed, and the complete backend regression/security gate
confirms legacy generation remains working.

`REPORT_FILE_VIEW = REACT`

`REPORT_GENERATION = LEGACY`

`REPORT_VIEW_MIGRATION_STATUS = PASS`
