# Security test transitions

## Converted from known failure to permanent pass

| Test | Phase 2 | Phase 3A |
| --- | --- | --- |
| `test_user_cannot_consult_other_company_edit_resource` | xfail / IDOR reproduced | normal pass / 404 |
| `test_user_cannot_edit_other_company_or_user` | xfail / objects changed | normal pass / 404 and unchanged |
| `test_user_cannot_change_other_users_password` | xfail / target password changed | normal pass / 404 and both unchanged |

The xfail decorators were removed only after each test passed with
`--runxfail`. No test was deleted.

## Added Phase 3A regression cases

Ten tests cover:

- anonymous Company access;
- legitimate own Company/User update;
- staff without global Company permission;
- superuser Company access;
- missing Company ID;
- legitimate self password change;
- superuser-authorized password change;
- staff cross-user password denial;
- missing User ID;
- anonymous password denial/preservation.

## Counts

- Before: 28 security tests = 6 pass + 22 xfail.
- After: 38 security tests = 19 pass + 19 xfail.
- Security fixes converted: 3.
- New regression tests: 10.
- New security failures: 0.

Strict mode after the change yields 19 pass and exactly 19 failures belonging
to deferred phases.
