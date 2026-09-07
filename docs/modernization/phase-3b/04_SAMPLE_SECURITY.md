# Phase 3B sample security

## Result

`samples_accessible_by(actor)` requires a coherent tenant graph:

```text
Sample.company == Sample.patient.company
Sample.company == Sample.patientexam.company
Sample.patient == Sample.patientexam.patient
Sample.type_exam == Sample.patientexam.type_exam
```

All constraints are applied in the database queryset.

## Selection and diagnostics

`examsSelect` first authorizes its Exam. It then resolves every submitted
sample ID from the authorized Sample queryset constrained to that Exam. The
complete set is validated before the first mutation, so one foreign or missing
ID denies the entire operation with 404.

This protects both sample `select` and `diagnostic`, plus the parent Exam's
diagnostic/report fields. Denial leaves all involved records unchanged.

## Nested mismatch coverage

Tests cover:

- own Exam plus own Sample: allowed;
- foreign Exam plus foreign Sample: denied;
- own Exam plus foreign Sample: denied before any update;
- own Exam plus nonexistent Sample: denied before any update;
- own Exam selection GET: allowed and contains only own samples;
- foreign/nonexistent Exam selection GET: 404;
- superuser Sample administration: allowed.

Generic delivery of the image behind `sample_url` remains Phase 3C media scope.
