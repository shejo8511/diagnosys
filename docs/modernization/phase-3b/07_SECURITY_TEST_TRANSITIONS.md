# Phase 3B security test transitions

## Reproduced before remediation

The six Phase 3B findings failed under `--runxfail` before implementation:

1. `test_user_exam_listing_excludes_other_company_exam`
2. `test_user_cannot_consult_other_company_exam_detail`
3. `test_user_cannot_select_other_company_sample`
4. `test_user_cannot_create_sample_against_other_company_exam`
5. `test_anonymous_user_cannot_download_private_pdf`
6. `test_user_cannot_download_other_company_pdf`

## Converted to normal regression tests

All six xfail markers above were removed only after the corresponding exploit
assertions passed. The anonymous PDF expectation changed from 403/404 to the
existing login redirect because Phase 3B added `login_required`; the test also
asserts that no PDF signature is returned.

## New Phase 3B tests

Twenty-two non-xfail security cases were added for:

- server-derived Patient/Exam Company during manipulated creation;
- owner, staff, superuser, anonymous, and nonexistent Exam behavior;
- owner, cross-tenant, nested mismatch, and nonexistent Sample behavior;
- authorized selection GET and cross/nonexistent selection GET denial;
- capture authorization-before-processing, zero denied rows/files, positive
  owner capture, and positive superuser capture;
- owner/staff/superuser/nonexistent PDF delivery and cross-tenant PDF
  generation denial.

Characterization tests modified: `0`.

## Deferred markers preserved

Thirteen strict xfail executions remain:

- CSRF: 9 parametrized cases;
- generic media: 1 case;
- WebSocket authentication/tenant/origin: 3 cases.

No test was deleted or weakened to conceal a vulnerability.
