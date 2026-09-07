# Phase 3B capture security

## Authorization order

`guardar_captura` now performs these steps:

1. Require the existing authenticated session and POST method.
2. Resolve `idExam` through `exams_accessible_by(request.user)`.
3. Compare submitted Patient identification and TypeExam name with the
   authorized Exam's canonical relations.
4. Only then decode base64, create directories, write JPEG data, and create an
   ExamSample using the authorized Exam's patient/type/company IDs.

The client-supplied identifiers no longer establish relationships.

## Denial guarantees

Cross-tenant, nonexistent, and nested-mismatch requests return 404 before
image parsing. Regression tests use both valid and deliberately invalid image
payloads and assert:

- zero ExamSample rows created;
- zero database state changes;
- zero temporary media files created;
- zero cross-tenant relationships created.

## Positive policy

Owner capture creates one coherent Sample and one temporary JPEG. Superuser
capture for an authorized platform-wide Exam also succeeds. Staff alone has no
cross-tenant scope through the shared authorization queryset.

The existing CSRF exemption is unchanged and remains a Phase 3C finding.
