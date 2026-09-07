# PDF characterization

Three tests pass with synthetic domain data.

- `render_to_pdf` returns status 200, `application/pdf`, non-empty content, and
  `%PDF-` magic bytes.
- `ReportExam01.getPDF` persists a non-empty PDF under the temporary test tree
  and updates the exam's current `exam_url` field.
- the owning authenticated user can retrieve that generated PDF through
  `abrir_pdf` and receives PDF content.

Byte-for-byte output is intentionally not asserted. Missing synthetic logos
produce xhtml2pdf warnings but do not prevent a valid PDF.

## Legacy testability behavior

`ReportExam01.getPDF` wraps an `HttpResponse` inside another `HttpResponse`.
Consuming the inner response emits request-finished handling and closes the
active database connection. Tests use `django_db(transaction=True)` so Django
can reopen it; implementation was not changed.

Anonymous and cross-company PDF delivery both reproduce as security failures.
