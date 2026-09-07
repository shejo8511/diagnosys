# Phase 8D frontend security review

## Trust and transport

The browser sends only numeric Exam/Sample IDs to a known `/api/v1` route.
`getSampleImage` validates both IDs as positive integers. The central client
rejects protocol/protocol-relative inputs, forces `credentials: same-origin`,
sets `Accept: image/jpeg`, maps standard API errors without copying raw bodies,
and rejects any successful non-allowlisted Content-Type before creating a
Blob URL.

Authorization, tenant scope, nested-resource coherence and file containment
remain backend-only decisions. React uses identical neutral text for 403/404
unavailability and the existing one-shot session-expiry handler for an
authentication-required response.

## Static boundary scan

Production TypeScript/TSX contains:

| Check | Result |
| --- | --- |
| raw `fetch` outside `src/api/client.ts` | 0 |
| `dangerouslySetInnerHTML` | 0 |
| localStorage / sessionStorage | 0 / 0 |
| IndexedDB / CacheStorage | 0 / 0 |
| `console.log` / `console.debug` | 0 / 0 |
| `/media/` construction | 0 |
| `image_url` / `report_url` consumption | 0 / 0 |
| camera / `getUserMedia` / canvas | 0 / 0 / 0 |
| `any` / `@ts-ignore` / `@ts-nocheck` in changed media code | 0 / 0 / 0 |
| Patient PII in media URL or image alt | 0 |

Architecture tests enforce central fetch ownership and the storage/logging
prohibitions. Component tests prove technical-only endpoint construction,
content-type denial, neutral failures, session expiry, focus behavior, Blob
eviction and URL revocation.

No explicit Download action exists. No preload/prefetch or automatic image
retry exists. Browser-native save/screenshot behavior is documented rather
than misrepresented as preventable.

`DANGEROUS_HTML_USAGE = 0`

`FRONTEND_CLINICAL_MEDIA_SECURITY_STATUS = PASS`
