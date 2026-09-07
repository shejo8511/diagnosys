# Phase 10 strangler status

The current map in `../phase-8/04_FRONTEND_STRANGLER_MAP.md` is updated.

| Area | Owner after Phase 10 |
| --- | --- |
| AUTH_LOGIN | REACT: /app/login |
| AUTH_LOGOUT | REACT: explicit AppShell action, also available on mobile |
| SESSION_LIFECYCLE | REACT: guarded bootstrap, cache isolation, expiry and safe returns |
| LEGACY_AUTH | PRESERVED: /user/signin/ and /user/signout/ |
| PATIENT_LIST / PATIENT_DETAIL / PATIENT_CREATE | REACT |
| PATIENT_UPDATE | LEGACY; API concurrency foundation blocked |
| EXAM_LIST / EXAM_DETAIL | REACT |
| CLINICAL_MEDIA / REPORT_FILE_VIEW | REACT |
| EXAM_CREATE / CAPTURE / REPORT_GENERATION / WEBSOCKET_UI | LEGACY |

Login page and shell retain explicit classic-system links. Legacy login's
existing home redirect remains unchanged; React returnTo does not redefine
legacy next semantics. The new route stays inside /app and does not shadow
/user, /company, /patient, /exam, /api, /media or /admin.

Django templates removed by Phase 10: **0**. No clinical write UI is added.
Channels remains required and untouched. Celery and Redis remain absent.
SQLite removal is not authorized and its legacy freeze/delta decision remains.
