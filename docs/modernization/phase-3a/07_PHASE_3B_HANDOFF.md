# Phase 3B handoff

## Ready state

The minimal Company/User authorization foundation is reusable, Company and
password ID manipulation regressions are green, legitimate owner/superuser
flows pass, and protected storage/database targets are unchanged.

`SAFE_TO_START_PHASE_3B = YES` for authorization work only.

## Deferred findings (19 strict failures)

- Patient: current lookup/list controls pass; broader patient authorization is
  Phase 3B.
- Exam: global list, detail IDOR, and interpretation mutation are deferred.
- Sample: foreign selection/diagnostic mutation is deferred.
- Capture: foreign exam linkage and capture authorization are deferred.
- PDF: anonymous and cross-company delivery are deferred.
- Media: public DEBUG media delivery is deferred.
- CSRF: nine mutating endpoint cases remain explicit xfails.
- WebSocket: anonymous access, cross-room access, and Origin validation remain
  explicit xfails.
- Global lists and legacy routes remain unchanged.

## Next exact step — do not execute automatically

Start **FASE 3B — PATIENT + EXAM + SAMPLE + CAPTURE + PDF AUTHORIZATION**:

1. extend tenant-scoped querysets from the authenticated user's owned Company;
2. secure Patient and Exam reads before mutations;
3. secure Sample selection and Capture linkage atomically;
4. secure PDF generation/delivery using the same Company boundary;
5. convert only the corresponding reproduced xfails after behavior is fixed;
6. preserve all 51 characterization tests and repeat database/media/migration
   integrity verification.

Do not combine Phase 3B with CSRF-global, WebSocket, framework, Celery, or
SQLite modernization.
