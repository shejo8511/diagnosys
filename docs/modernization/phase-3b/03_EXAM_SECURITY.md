# Phase 3B exam security

## Result

`exams_accessible_by(actor)` limits PatientExam objects to manageable
companies and requires `PatientExam.company == PatientExam.patient.company`.
Foreign and nonexistent exam IDs resolve to 404.

## Secured operations

- Exam list is tenant-scoped. This is the minimal
  `OBJECT_AUTHORIZATION_REQUIRED_LIST_SCOPE` needed to prevent direct clinical
  disclosure; unrelated global lists remain deferred.
- Exam detail uses `get_object_or_404()` over the authorized queryset and loads
  only samples authorized through that exam.
- Exam selection GET/POST authorizes the exam before reading or mutating it.
- Capture and PDF flows authorize the exam before processing.
- Exam/report generation re-authorizes the exam inside `ReportExam01.getPDF`.

## Creation

`videoStream` and `streamExam` do not accept a Patient object ID or Company as
the ownership source. They resolve/create a Patient by identification inside
the authenticated user's Company and create/reuse the Exam in that same
Company. A submitted foreign `company_id` or `patient_id` is ignored.

## Verified actors

- Owner: own list/detail/create/select flow passes.
- Other tenant: list exclusion and object operations return 404/no disclosure.
- Nonexistent ID: 404.
- Anonymous: login redirect.
- Superuser: platform-wide detail access passes.
- Staff alone: foreign detail returns 404.

No TypeExam catalog authorization or CSRF exemption was changed; those are not
tenant-owned Exam objects or are explicitly Phase 3C scope.
