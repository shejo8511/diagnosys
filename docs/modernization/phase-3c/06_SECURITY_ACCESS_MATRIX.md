# Phase 3C security access matrix

Legend: `DENY` means a login redirect or 404/closed socket with no protected
content, group membership, or state change.

| Surface | Anonymous | Owner | Other tenant | Staff, not superuser | Superuser |
| --- | --- | --- | --- | --- | --- |
| CSRF-protected session write, missing token | 403/redirect by flow | 403 | 403 plus object authorization | 403 | 403 |
| CSRF-protected legitimate write, valid token | authentication required | allow within existing object policy | DENY | own tenant only | platform policy |
| Private WebSocket Company room | close 4401 | allow trusted Origin | close 4403 | own room only | allow existing Company room |
| WebSocket with untrusted Origin | DENY | DENY | DENY | DENY | DENY |
| Tenant clinical `/media/` reference | login redirect | allow | 404 | own tenant only | allow |
| Unreferenced/missing/traversal media | login redirect or 404 | 404 | 404 | 404 | 404 |
| Global Company/User listing | login redirect | 404 unless superuser | 404 | 404 | allow all scoped Companies |
| Logout GET / missing-CSRF POST | login redirect / 403 | 405 / 403, session retained | N/A | 405 / 403 | 405 / 403 |
| Logout valid-CSRF POST | authentication required | logout | N/A | logout | logout |
| Patient/Exam/Sample/PDF | Phase 3A/3B rules preserved | allow own | 404 | own only | platform-wide |

Global catalog objects (Membership, location catalogs, TypeExam) are shared
platform data rather than tenant-owned rows. Phase 3C adds CSRF to their
mutations but does not invent tenant ownership or a new capability model.
