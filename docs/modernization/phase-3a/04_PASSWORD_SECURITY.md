# Password security

## Fix

`change_user_password` now resolves `user_id` through
`users_manageable_by(request.user)`:

- authenticated actor changing self: allowed;
- superuser changing another user: allowed;
- normal or staff-only actor targeting another user: 404;
- nonexistent ID: 404;
- anonymous actor: existing login redirect.

The password is still written exclusively with Django `set_password()`. No
algorithm, validator, session policy, form, or template was changed.

## Regression evidence

- manipulated user B ID is denied;
- user A and user B password hashes remain valid for their original synthetic
  passwords after denial;
- staff without global permission receives 404 and both passwords remain
  unchanged;
- self password change succeeds and verifies through `check_password()`;
- superuser-authorized change succeeds and the superuser's own password remains
  unchanged;
- nonexistent IDs return 404;
- anonymous POST redirects and preserves the target password;
- CSRF enforcement on this non-exempt endpoint remains green.

No password values are logged or documented.
