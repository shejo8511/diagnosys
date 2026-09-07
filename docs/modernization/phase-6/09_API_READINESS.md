# Phase 6 API readiness

Phase 6 adds no serializer, API URL or endpoint. This classifies whether the
existing application operation can be called without constructing an HTTP
request.

| Area | Classification | Evidence / remaining work |
| --- | --- | --- |
| Company management | `API_READY` | registration and Company/User update accept explicit validated values, authorize internally and return models |
| User/password management | `API_READY` | password service accepts actor/target/password and preserves Django hashing and management scope |
| Patient | `PARTIALLY_API_READY` | tenant patient lookup and get/create are reusable; no separate patient-update use case exists in current behavior to extract |
| Exam | `API_READY` | get/create and session orchestration accept explicit inputs and return model/result data |
| Sample | `API_READY` | coherent sample creation and all-or-deny report-state updates are HTTP-independent |
| Capture | `API_READY` | explicit base64 payload in, structured result out; authorization precedes decode |
| Reporting | `API_READY` | authorized generation returns bytes/path/result; delivery headers/streaming remain adapters |

The future API layer must still provide serializers/input validation,
authentication, permissions, exception mapping, throttling policy, content
negotiation, versioned URLs and response schemas. It must call these services
and selectors rather than recreate their authorization or mutations.

`SAFE_TO_BEGIN_API_FOUNDATION = YES`

DRF is already present in the verified dependency baseline but is deliberately
unused in Phase 6. No API implementation or frontend change was made.

`API_READINESS_STATUS = PASS`
