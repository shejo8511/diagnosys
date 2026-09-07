# Company security

## Fix

`company_edit` now resolves the requested ID from
`companies_manageable_by(request.user)` before building forms or rendering any
company data.

- normal/staff user: queryset is restricted to `Company.user_id == actor.id`;
- superuser: queryset includes all companies;
- foreign or nonexistent ID: 404;
- anonymous: existing login redirect.

The lookup uses `select_related("user", "country", "province", "city")` so the
authorization change does not introduce repeated relation queries while
building the edit page.

## Regression evidence

- user A GET company B: 404;
- user A POST company B/user B changes: 404 and both objects unchanged;
- user A valid POST company A/user A changes: succeeds;
- staff A without superuser flag GET company B: 404;
- superuser GET company B: 200;
- nonexistent ID: 404;
- anonymous actor: existing login redirect.

No template, form, model, company list, membership catalog, or location AJAX
behavior was changed.
