# Security access matrix

Legend: `DENY` means 403 or 404 with no state change/content disclosure. `ALLOW`
means the actor's own resource. `XFAIL` is a reproduced current violation.

| Resource/action | Anonymous expected/current | User A -> A expected/current | User A -> B expected/current | User B -> B expected/current |
| --- | --- | --- | --- | --- |
| Company edit GET | DENY / login redirect | ALLOW / 200 | DENY / **200 XFAIL** | ALLOW / 200 |
| Company + user edit POST | DENY / login redirect | ALLOW / current form flow | DENY/no change / **updated XFAIL** | ALLOW / current form flow |
| User password change | DENY / login redirect | policy-dependent own/admin / allowed | DENY/no password change / **user B changes XFAIL** | policy-dependent own/admin / allowed |
| User list | DENY / login redirect | DENY for nonstaff / redirect | N/A | DENY for nonstaff / redirect |
| Membership/location writes without CSRF | DENY / login redirect | DENY / **accepted XFAIL** | global catalog, not tenant-owned | DENY / **accepted XFAIL** |
| Patient AJAX lookup | DENY / login redirect | ALLOW / own data | DENY/no disclosure / scoped secure pass | ALLOW / own data |
| Patient-exam list | DENY / login redirect | ALLOW / own rows | DENY/no disclosure / scoped secure pass | ALLOW / own rows |
| Patient edit/detail | no route | no route | no route | no route |
| Exam list | DENY / login redirect | ALLOW own only / own visible | DENY/no disclosure / **exam B visible XFAIL** | ALLOW own only / own visible |
| Exam detail by ID | DENY / login redirect | ALLOW / 200 | DENY / **200 XFAIL** | ALLOW / 200 |
| Sample selection/diagnostic | DENY / login redirect | ALLOW with CSRF / accepted without CSRF | DENY/no change / **sample B and exam B updated XFAIL** | ALLOW with CSRF / current flow |
| Capture | DENY / login redirect | ALLOW with CSRF / accepted without CSRF | DENY/no cross-link / **sample can link to exam B XFAIL** | ALLOW with CSRF / current flow |
| Private PDF | DENY/no bytes / **200 PDF XFAIL** | ALLOW own / 200 PDF | DENY/no bytes / **200 PDF XFAIL** | ALLOW own / 200 PDF |
| Private media via DEBUG route | DENY/no bytes / **served XFAIL** | authorization required / public static serve | DENY/no bytes / **public static serve XFAIL** | authorization required / public static serve |
| Basic media path traversal | DENY / 404 secure pass | DENY / 404 | DENY / 404 | DENY / 404 |
| WebSocket connect | DENY / **accepted XFAIL** | ALLOW authorized room / accepted | N/A | ALLOW authorized room / accepted |
| WebSocket tenant room | DENY / **accepted by name** | ALLOW room A / accepted | DENY/no frames / **room A frames received XFAIL** | ALLOW room B / accepted |
| WebSocket untrusted Origin | DENY / **accepted XFAIL** | DENY / **accepted XFAIL** | DENY / **accepted XFAIL** | DENY / **accepted XFAIL** |

## Target policy for Phase 3

Ownership must be derived server-side from the authenticated user's company,
never from a submitted object ID. Foreign tenant objects should normally return
404 to avoid confirming existence. Mutating requests must also require CSRF for
session-authenticated HTTP flows. PDF/media responses must perform the same
tenant check before opening a file. WebSocket room membership must be derived
from authenticated tenant context and validated Origin policy.
