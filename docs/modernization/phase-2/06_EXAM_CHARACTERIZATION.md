# Exam and sample characterization

Eight tests pass.

- `TypeExamForm` uppercases the name.
- enabled exam types render in the current list.
- enabled exams render in the current exam list.
- own-company exam detail exposes the related patient and samples.
- `videoStream` reuses an existing patient/exam for the same local date.
- `streamExam` exposes existing samples for the current exam.
- `savePatientImg` creates coherent patient/type/exam/company relations.
- exam, type, and sample enabled/selection defaults are preserved.

The exam fixture date uses `America/Guayaquil`; Python's process-level
`date.today()` was one day ahead during execution because the process timezone
was UTC, while application helpers explicitly compute Guayaquil time.

Unscoped exam list/detail, foreign sample selection, and a foreign exam ID in
capture are not accepted as characterization. They are reproduced as desired
security failures.
