# Phase 3D Content Security Policy readiness

## Decision

`CSP_STATUS = REQUIRES_INLINE_SCRIPT_MIGRATION + REQUIRES_CDN_REVIEW`

A restrictive Content Security Policy was not enabled in Phase 3D because it
would currently break application pages. The template inventory found 11 files
containing script blocks, 18 script tags (including commented markup), inline
JavaScript and four inline event handlers. Enabling a permissive policy with
`unsafe-inline` would create a misleading security signal and is not accepted
as production hardening.

## External-source inventory

Templates currently reference resources from these origins:

- `cdn.jsdelivr.net`
- `code.jquery.com`
- `fonts.googleapis.com`
- `maxcdn.bootstrapcdn.com`
- `stackpath.bootstrapcdn.com`

No iframe usage was found in the scoped template scan. Each external asset
still needs ownership, version, integrity and availability review; duplicated
or obsolete CDN use should be removed during the dependency cleanup phase.

## Safe enablement sequence

1. Move inline scripts into versioned static files and replace inline event
   attributes with event listeners.
2. Inventory every script, style, font, image, connection and frame origin from
   rendered production-like pages.
3. Self-host stable assets where practical; pin reviewed third-party assets and
   use subresource integrity where supported.
4. Introduce a report-only policy with collection that excludes clinical data,
   session values, full URLs and request bodies.
5. Exercise all exam capture, report, user, company and patient workflows.
6. Resolve violations, then enforce a nonce- or hash-based policy without
   `unsafe-inline` and with a narrowly scoped allowlist.

Until those steps are complete, CSP is a documented production-readiness
dependency, not a silently disabled control.
