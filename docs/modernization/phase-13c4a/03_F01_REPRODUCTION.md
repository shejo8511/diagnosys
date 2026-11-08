# F01 integration reproduction

Before modifying product code, a single external integration test ran against
the frozen base with PostgreSQL, temporary synthetic media, the actual capture
and report services, the actual Patient PATCH API and the real PDF renderer.

The test created a synthetic actor/company/patient/exam, captured and selected
a valid image at the legacy location, and generated a PDF containing that image.
It obtained the Patient ETag and changed identification using If-Match.
With actor, company, exam, sample and controlled date preserved, regeneration
raised FileNotFoundError at report_path.write_bytes because the newly computed
parent directory did not exist.

The legacy image and previous PDF retained identical bytes. No real media or
production database was accessed. The private reproduction receipt records
statuses and failure category without raw requests or Patient values.
