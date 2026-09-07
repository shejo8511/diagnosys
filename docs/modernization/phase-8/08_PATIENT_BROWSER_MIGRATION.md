# Phase 8 Patient Browser migration

## Delivered read-only slice

| Route | API | State coverage |
| --- | --- | --- |
| `/app/patients` | `GET /api/v1/patients/?page=N` | loading, empty, error, data, previous/next, page position |
| `/app/patients/:patientId` | `GET /api/v1/patients/{id}/` | loading, data, invalid id, 404, network/error |

The list requests one backend page and relies on the established default of
20 and maximum of 100; it neither supplies a huge `page_size` nor downloads
the dataset. `next` and `previous` decide button availability. Current/total
page text derives from backend `count` and the contract page size.

The UI displays only Patient fields already approved in Phase 7. It contains
no Company ID comparison and performs no tenant filtering. The backend
selector is the sole authorization boundary. Detail 404 renders “not
available” for absent and cross-tenant identifiers alike.

Patient create is intentionally not linked or invoked even though POST exists.
Patient update/delete controls and calls do not exist because update remains
an unapproved API/business-contract gap. There is no speculative exam,
capture, report, media, or WebSocket interface.

The shell remains responsive while page queries change by using TanStack
Query's previous-page placeholder. Semantic table/navigation/definition-list
markup, real buttons/links, visible keyboard focus, loading live regions, and
sanitized alerts form the first accessibility baseline.

The local integration smoke test returned:

- 200 HTML for `/app/`, `/app/patients`, and `/app/patients/41` through Vite
  SPA fallback;
- 200 JSON for proxied `/api/v1/auth/csrf/` without logging its value;
- expected 403 JSON for proxied current User without a session.

`PATIENT_CREATE_MIGRATED = NO`

`PATIENT_UPDATE_MIGRATED = NO`

`PATIENT_BROWSER_STATUS = PASS`
