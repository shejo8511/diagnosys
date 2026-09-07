# Phase 3 readiness

## Decision

`SAFE_TO_START_SECURITY_FIXES = YES`.

The PostgreSQL-only harness is fail-closed, characterization is green, the
security suite distinguishes 6 existing controls from 22 known failures, all
protected-target hashes are unchanged, and the nine required migrations are
preserved.

This does not authorize business refactoring, Django upgrades, Celery removal,
SQLite removal, or production deployment changes.

## Security remediation priority

- **P0:** enforce tenant ownership/authorization on company, user/password,
  exam, sample/capture, and PDF paths; deny anonymous PDF delivery.
- **P1:** remove mutating CSRF exemptions and enforce authenticated WebSocket
  access, tenant-bound rooms, and Origin validation.
- **P2:** replace public DEBUG media delivery with an authorization-aware file
  delivery policy; resolve global user/exam visibility and duplicate/shadowed
  URL behavior.
- **P3:** normalize logout/redirect behavior, repair membership template
  namespacing, improve malformed-input/error behavior, and extend registration
  coverage.

## Next exact step (do not execute in Phase 2)

Start **FASE 3 — SECURITY REMEDIATION** with one narrowly scoped P0 change:

1. define a reusable current-company ownership check;
2. apply it first to `company_edit` and `change_user_password`;
3. change only those associated security xfails to expected passes;
4. run characterization, security baseline, strict security mode, and protected
   target integrity checks;
5. proceed endpoint-by-endpoint through exam/sample/capture and PDF, preserving
   all legitimate characterization behavior.

Do not combine the first security patch with framework upgrades or business
logic refactoring.
