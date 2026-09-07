# User and membership security

## User policy

The current OneToOne model has no subordinate users inside a company. User
management through `company_edit` therefore follows the Company resource:

- owner may update the user attached to the owner's Company;
- superuser may update a platform-managed Company/User;
- staff alone has no global permission;
- another tenant's Company/User resolves to 404 before forms are bound.

The existing cross-company POST regression now passes normally and verifies
both company B and user B remain unchanged.

## Membership classification

`Membership` is a global plan catalog referenced by Company, not a User-Company
assignment model. There is no cross-company membership relationship to scope in
Phase 3A, so `MEMBERSHIP_CROSS_COMPANY_FIXED = NOT_APPLICABLE`.

The existing membership mutation remains CSRF-exempt and remains an explicit
known security failure. Restricting catalog capabilities or removing the CSRF
exemption would be a separate authorization/CSRF policy change and is deferred.

## Global lists

`listUsers` remains global for its existing staff gate. The Phase 3A lookup
policy does not grant staff a global edit/password bypass, and global-list
redesign is explicitly deferred.
