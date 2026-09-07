# Phase 3C handoff

## Exact next phase

```text
FASE 3C — CSRF + WEBSOCKET + MEDIA + GLOBAL LISTS + ROUTE SECURITY
```

Do not upgrade technology or remove legacy components in Phase 3C.

## Preserved findings

- Nine strict CSRF failures: Membership, location catalogs, Exam selection,
  TypeExam edit, Capture, videoStream, and streamExam.
- Three strict WebSocket failures: anonymous authentication, cross-tenant room
  authorization, and untrusted Origin.
- One strict generic DEBUG media-delivery failure.
- Remaining global lists not inseparable from Phase 3B object authorization.
- Duplicate/shadowed routes and equivalent route-security findings.

## Proven foundation

- Company/User authorization primitives from Phase 3A remain green.
- Patient/Exam/Sample querysets establish reusable database-backed tenant
  ownership.
- Capture authorizes before image processing.
- Clinical PDF generation and delivery authorize the Exam first.
- Cross-tenant object semantics are consistently 404; anonymous HTML flows may
  redirect to login.
- Superuser remains platform-wide; staff alone remains tenant-bound.

## Constraints to carry forward

- PostgreSQL test database and temporary test media only.
- Zero writes to `diagnosysdb`, SQLite, and real media.
- No models, schema, migrations, dependency, Django, Python, PostgreSQL,
  Celery, Channels, or storage redesign unless a later phase explicitly
  authorizes it.
- Preserve all characterization and 3A/3B security regressions.

Phase 3C has not been executed.
