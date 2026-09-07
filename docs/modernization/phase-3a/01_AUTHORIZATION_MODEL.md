# Phase 3A authorization model

Documented before authorization implementation.

## Real model semantics

- Authentication uses Django's concrete `auth.User` model.
- `Company.user` is a `OneToOneField(User)`. A company has exactly one owning
  user and there is no company-user assignment or organization membership
  table.
- `Company.membership` points to `Membership`, which is a global commercial
  plan/catalog entry. It is not the relationship between User and Company.
- There is no currently selected company in session or request state. Existing
  code determines the current company with `Company.user_id == request.user.id`.
- `is_superuser` is the existing platform-administrator signal. The navigation
  exposes registration, catalogs, user list, and global exam list only to a
  superuser.
- `is_staff` gates `listUsers` internally, but the Phase 1 test strategy
  explicitly defines “staff without global permission.” Staff alone therefore
  must not become a cross-tenant authorization bypass.
- There is no separate company-administrator role. The owning user is the only
  user inside that company's modeled boundary.

## Actor/resource policy

| Actor | Resource | Real relation | Current rule | Target secure rule |
| --- | --- | --- | --- | --- |
| anonymous | Company/User | none | login decorators redirect | preserve authentication requirement |
| normal user A | Company A | `Company.user_id == actor.id` | allowed | allow read/update |
| normal user A | Company B | no relation | currently allowed by supplied ID | return 404, no read/write |
| staff A, not superuser | Company A | owner | allowed | allow own company |
| staff A, not superuser | Company B | no relation | currently allowed | return 404; staff is not global |
| superuser | any Company | platform administrator | UI implies global administration | allow global management |
| normal user A | User A | same primary key and owns Company A | currently allowed by supplied ID | allow self password change |
| normal user A | User B | no modeled relationship | currently allowed by supplied ID | return 404, preserve both passwords |
| staff A, not superuser | User B | no modeled relationship | currently allowed | return 404 |
| superuser | any User | platform administrator | global admin UI intent | allow password change with Django hashing |
| any actor | Membership | global plan catalog, not tenant membership | any authenticated actor can mutate; CSRF exempt | cross-tenant rule not applicable; defer catalog capability and CSRF to later phase |

## Minimal primitives

Phase 3A will use restricted querysets rather than retrieve-then-check logic:

- `companies_manageable_by(actor)` returns all companies for superuser and only
  the actor-owned company otherwise.
- `users_manageable_by(actor)` returns all users for superuser and only the
  actor's own user otherwise.

Views then call `get_object_or_404()` against those querysets. This keeps the
mechanism small, reusable, and non-enumerating without creating a service
architecture.

## Failure semantics

- Anonymous access retains the existing login redirect.
- A valid but unauthorized or nonexistent Company/User ID returns **404**.
- The same 404 semantics avoid confirming whether a foreign tenant resource
  exists.
- Form validation failures preserve the existing response behavior.

## Deferred scope

Patient, Exam, Sample, Capture, PDF, Media, CSRF, WebSocket, global lists,
legacy routes, and logout remain unchanged in Phase 3A.
