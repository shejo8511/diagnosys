# Phase 3B PDF security

## Delivery

`abrir_pdf` now requires authentication and resolves PatientExam through
`exams_accessible_by(request.user)` before reading `exam_url` or opening the
file.

- Anonymous: redirected to login; no PDF bytes returned.
- Other tenant: 404; no PDF bytes returned.
- Owner: existing PDF content type and streaming behavior retained.
- Superuser: platform-wide delivery allowed.
- Staff alone: foreign PDF returns 404.
- Nonexistent Exam: 404.

## Generation

`ReportExam01.getPDF` retains its callable contract but resolves the actor and
authorizes the Exam before inspecting samples, computing a path, rendering, or
writing a PDF. The report uses the authorized Exam's Company branding rather
than treating the actor ID as ownership.

A direct cross-tenant generation regression test asserts `Http404`, unchanged
`exam_url`, and no new temporary file.

The xhtml2pdf renderer and report layout were not refactored. Generic DEBUG
media serving remains deliberately deferred to Phase 3C.
