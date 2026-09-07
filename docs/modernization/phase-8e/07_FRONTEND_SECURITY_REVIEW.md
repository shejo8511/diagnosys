# Phase 8E frontend security review

| Control | Evidence | Result |
| --- | --- | --- |
| explicit demand | report query is absent until `Ver informe` | PASS |
| authorized transport | existing same-origin `apiBlobRequest` | PASS |
| raw component fetch | architecture test permits raw fetch only in central client | 0 |
| resource identity | positive integer Exam ID only | PASS |
| Patient PII in URL | endpoint and Blob URL contain no Patient data | 0 |
| media validation | exact `application/pdf` allowlist | PASS |
| unexpected 200 body | rejected before object-URL creation | PASS |
| persistence/prefetch | no browser storage, service worker, offline cache or prefetch | 0 |
| data URL/Base64 | forbidden by architecture test | 0 |
| dangerous HTML | no `dangerouslySetInnerHTML`, object or embed | 0 |
| PDF logging | no PDF/report-content logging | 0 |
| automatic retry | disabled; eligible failures expose manual retry only | PASS |
| session expiry | shared one-shot authentication handling | PASS |
| anti-enumeration UI | 403 and 404 use the same neutral state | PASS |
| object-URL lifecycle | close and unmount tests prove revocation | PASS |
| accessibility | labelled dialog/iframe, status, close, Escape and focus return | PASS |

The native browser viewer may provide its own print/download controls. Phase
8E adds no explicit Download, Print or Share action and does not claim DRM or
screenshot prevention. The final CSP must allow `frame-src blob:` but remains
deferred to the reviewed preproduction deployment policy.

`DANGEROUS_HTML = 0`

`FRONTEND_SECURITY_REVIEW_STATUS = PASS`
