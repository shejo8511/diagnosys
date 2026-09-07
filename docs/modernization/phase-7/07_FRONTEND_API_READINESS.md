# Phase 7 frontend API readiness

| Future frontend capability | Status | Current v1 contract |
| --- | --- | --- |
| Auth | `API_AVAILABLE` | CSRF bootstrap, session create/delete, current user |
| Current user | `API_AVAILABLE` | explicit safe representation |
| Company context | `API_AVAILABLE` | current Company GET/PATCH |
| Patient list | `API_AVAILABLE` | scoped search/order/pagination |
| Patient detail | `API_AVAILABLE` | scoped resource |
| Patient create/update | `PARTIAL` | tenant-derived get/create exists; no invented update use case |
| Exam list | `API_AVAILABLE` | scoped search/order/pagination summary |
| Exam detail | `API_AVAILABLE` | intentional detail plus authorized samples |
| Exam create | `API_AVAILABLE` | start/reuse service action |
| Sample operations | `API_AVAILABLE` | coherent report-state/selection action |
| Capture | `API_AVAILABLE` | current base64 protocol through capture service |
| Reporting | `API_AVAILABLE` | generation action and protected PDF route |
| Media | `API_AVAILABLE` | Exam/Sample ID-based PDF/image routes |

The API surface is sufficient to begin an incremental same-origin frontend
foundation for currently supported workflows. Patient editing must remain
unavailable in a new client until a real business contract and service are
approved; this does not block migrating existing supported behavior.

`SAFE_TO_BEGIN_FRONTEND_FOUNDATION = YES`

This is not authorization to remove Django templates, forms, Channels or the
legacy reconciliation SQLite artifact.
