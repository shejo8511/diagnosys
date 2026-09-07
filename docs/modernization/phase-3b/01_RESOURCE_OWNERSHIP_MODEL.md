# Phase 3B resource ownership model

This map records the real Django model graph and endpoint behavior before the
Phase 3B implementation.

## Common actor policy

- Tenant owner: the authenticated user related by `Company.user`.
- Platform administrator: `is_superuser=True`, with platform-wide access.
- Staff alone: no cross-tenant privilege.
- Foreign or nonexistent clinical object: 404 to avoid enumeration.
- Anonymous HTML endpoint: existing login redirect is retained where
  `login_required` applies.

## Ownership map

| Resource | Primary model | Company ownership path | Parent resource | Authorized actors | Superuser behavior | Cross-tenant policy | Current lookup method | Secure lookup method |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Patient | `patient.Patient` | `Patient.company -> Company.user` | Company | company owner; superuser | all patients | 404/no disclosure or mutation | tenant-filtered list/search; creation helper receives a company ID | `patients_accessible_by(actor)`; create company derived from authenticated actor |
| Exam | `patient.PatientExam` | `PatientExam.company -> Company.user`, corroborated by `PatientExam.patient.company` | Patient | company owner; superuser | all coherent exams | 404/no disclosure or mutation | global queryset in list/detail; create helper receives patient/company IDs | `exams_accessible_by(actor)` plus server-derived company/patient consistency |
| Sample | `patient.ExamSample` | `ExamSample.company -> Company.user`, corroborated through `patientexam.company` and `patient.company` | PatientExam | company owner; superuser | all coherent samples | 404/no state change | global ID lookup during selection and global exam-ID filtering | `samples_accessible_by(actor)` constrained to the already-authorized exam |
| Capture | prospective `ExamSample` | submitted exam must resolve through `PatientExam.company -> Company.user`; patient/type/company are then derived from that exam | PatientExam | company owner; superuser | may capture for an authorized platform-wide exam | authorize before decode/filesystem/row creation | image is decoded and written before the submitted exam ID is validated | scoped exam lookup first; reject submitted relationship mismatches; process only canonical relations |
| PDF | `PatientExam.exam_url` and the file it references | authorize `PatientExam.company -> Company.user` before resolving `exam_url` | PatientExam | company owner; superuser | may generate/deliver any coherent exam report | login redirect for anonymous; 404 for foreign/nonexistent | global exam lookup followed immediately by file open; generation accepts a raw exam ID | scoped exam lookup before generation/path resolution/file open |

## Relationship invariants

An accessible exam must satisfy:

```text
PatientExam.company == PatientExam.patient.company
```

An accessible sample must satisfy:

```text
ExamSample.company == ExamSample.patient.company
ExamSample.company == ExamSample.patientexam.company
ExamSample.patient == ExamSample.patientexam.patient
ExamSample.type_exam == ExamSample.patientexam.type_exam
```

These checks are expressed as database queryset constraints. They prevent a
malformed indirect relationship from crossing a tenant boundary without adding
a model or schema change.

## Exposed operations

- Patient has no direct detail/edit/delete URL. Its exposed surfaces are the
  tenant-scoped patient/exam list, AJAX identification lookup, and creation as
  part of `videoStream`/`streamExam`.
- Exam is exposed through list, detail, creation, selection/report generation,
  capture, and PDF delivery.
- Sample is exposed through detail/report contexts, selection/diagnostic
  mutation, capture creation, and report generation.
- `TypeExam` is a global catalog and is not a tenant-owned clinical record.
- Generic `/media/` delivery remains deferred to Phase 3C; only the clinical
  PDF endpoint is in Phase 3B scope.

No implementation starts until this ownership map is fixed as the Phase 3B
authorization contract.
