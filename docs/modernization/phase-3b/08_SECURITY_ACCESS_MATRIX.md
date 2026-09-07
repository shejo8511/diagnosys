# Phase 3B security access matrix

Legend: `DENY` is login redirect or 404 with no protected content/state change.

| Resource/action | Before Phase 3B | Owner after | Other tenant after | Anonymous after | Superuser after | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| Patient search/list | already tenant-scoped | ALLOW | DENY/no disclosure | login redirect | ALLOW platform-wide | characterization + security |
| Patient creation ownership | Company derived in endpoint but not adversarially tested | ALLOW in own Company | submitted foreign Company/Patient IDs ignored | login redirect | no implicit creation tenant | new regression |
| Exam list | global/XFAIL | own only | excluded | login redirect | all coherent exams | converted regression |
| Exam detail | global IDOR/XFAIL | ALLOW | 404 | login redirect | ALLOW | converted + actor matrix |
| Exam creation | Company derived from current user | ALLOW | foreign hidden IDs cannot select ownership | login redirect | no implicit creation tenant | new regression |
| Selection GET/sample read | Exam partly filtered; indirect samples not scoped | ALLOW own | 404 | login redirect | ALLOW | new regression |
| Sample selection/diagnostic POST | foreign IDs mutated/XFAIL | ALLOW coherent Sample | 404/no state change | login redirect | ALLOW | converted + nested tests |
| Capture | image written before ownership; cross-link/XFAIL | one coherent row/file | 404, zero rows/files | login redirect | ALLOW | converted + denial/positive tests |
| PDF generation | raw actor/exam IDs, no internal scope | ALLOW | 404, zero file/DB change | not an HTTP surface | ALLOW by policy | new regression |
| PDF delivery | public and cross-tenant/XFAIL | 200 PDF | 404/no bytes | login redirect/no bytes | 200 PDF | two converted + actor matrix |
| Generic media delivery | public DEBUG route/XFAIL | DEFERRED | DEFERRED | DEFERRED | DEFERRED | Phase 3C |
| CSRF on clinical writes | exempt/XFAIL | DEFERRED | object authorization now applies | DEFERRED | DEFERRED | Phase 3C |
| WebSocket room/origin | unauthenticated/unscoped/XFAIL | DEFERRED | DEFERRED | DEFERRED | DEFERRED | Phase 3C |

`OBJECT_AUTHORIZATION_REQUIRED_LIST_SCOPE` applies only to the Patient/Exam
clinical lists covered above. Remaining global-list hardening is Phase 3C.
