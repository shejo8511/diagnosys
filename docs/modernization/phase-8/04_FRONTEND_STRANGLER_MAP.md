# Phase 8 frontend strangler map

| UI area | Classification | Current owner / reason |
| --- | --- | --- |
| AUTH LOGIN | `REACT_PHASE10` | `/app/login` reuses the existing Session + CSRF API |
| AUTH LOGOUT | `REACT_PHASE10` | explicit AppShell action; server-confirmed session termination |
| SESSION LIFECYCLE | `REACT_PHASE10` | cache isolation, protected expiry and validated return paths |
| LEGACY AUTH | `PRESERVED` | `/user/signin/` and `/user/signout/` remain supported |
| HOME/DASHBOARD | `LEGACY` | React has only a small shell landing page, not dashboard parity |
| COMPANY | `READY_NEXT` | React consumes current context; legacy owns profile mutation UI |
| USERS | `LEGACY` | no user-management UI migrated |
| PATIENT LIST | `REACT_PHASE8` | scoped, paginated `/app/patients` |
| PATIENT DETAIL | `REACT_PHASE8` | scoped `/app/patients/:patientId` |
| PATIENT CREATE | `REACT_PHASE8C` | CSRF-protected `/app/patients/new`; confirmed get-or-create only |
| PATIENT UPDATE | `API_GAP` | no approved service/contract; no React controls invented |
| EXAM LIST | `REACT_PHASE8B` | scoped, paginated, server-filtered `/app/exams` |
| EXAM DETAIL | `REACT_PHASE8E` | scoped read-only `/app/exams/:examId`; metadata, on-demand clinical media and existing report view |
| EXAM CREATE | `LEGACY` | start/create is a write workflow outside Phase 8B |
| SAMPLE METADATA | `REACT_PHASE8B` | read-only metadata nested in Exam Detail |
| SAMPLE MUTATIONS | `LEGACY` | selection/edit/delete remain in the classic workflow |
| CAPTURE | `DEFERRED` | legacy JS/WebSocket workflow is higher risk |
| CLINICAL MEDIA VIEW | `REACT_PHASE8D` | authorized Sample image fetched on demand by Exam/Sample resource IDs only |
| REPORT FILE VIEW | `REACT_PHASE8E` | existing PDF fetched on demand through the authorized Exam resource endpoint |
| REPORT GENERATION | `LEGACY` | generation and report-state mutation remain in the classic clinical workflow |
| WEBSOCKET | `DEFERRED` | Channels/consumer/routing unchanged; no speculative client |

The explicit rule is:

```text
React /app/*       -> authentication, migrated Patient read/write and Exam read-only functions
Django templates  -> every non-migrated workflow
Django /api/v1/*  -> sole business-data authority
```

No React route shadows `/user/`, `/company/`, `/patient/`, `/exam/`,
`/media/`, `/admin/`, or `/api/`. Linking to the classic UI is an intentional
strangler seam, not duplicated functionality.

`STRANGLER_MAP_STATUS = PASS`

Ownership summary updated by Phase 10 (clinical slices unchanged):

```text
PATIENT_LIST       = REACT
PATIENT_DETAIL     = REACT
PATIENT_CREATE     = REACT
PATIENT_UPDATE     = LEGACY
EXAM_LIST          = REACT
EXAM_DETAIL        = REACT
SAMPLE_METADATA    = REACT
CLINICAL_MEDIA_VIEW = REACT
REPORT_FILE_VIEW    = REACT
REPORT_GENERATION   = LEGACY
EXAM_CREATE        = LEGACY
SAMPLE_MUTATIONS   = LEGACY
CAPTURE            = LEGACY
AUTH_LOGIN         = REACT
AUTH_LOGOUT        = REACT
SESSION_LIFECYCLE  = REACT
LEGACY_AUTH        = PRESERVED
WEBSOCKET_UI       = LEGACY
```
