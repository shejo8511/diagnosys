# Phase 8D cache and privacy policy

## Endpoint policy

Before Phase 8D the authorized `FileResponse` had no `Cache-Control`, `Pragma`,
or `Expires` header. This was classified
`CLINICAL_MEDIA_CACHE_POLICY_GAP`. The narrow endpoint hardening now sends:

```text
Cache-Control: private, no-store
Pragma: no-cache
Content-Disposition: inline; filename="sample-image.jpg"
X-Content-Type-Options: nosniff
```

`private, no-store` prohibits intentional public/shared caching and instructs
the browser not to store the response. `Pragma: no-cache` supplies a legacy
HTTP compatibility signal. `nosniff` continues to come from Django
`SecurityMiddleware`. The generic inline filename avoids propagating the
storage-derived basename. Content length and authorized JPEG delivery remain
unchanged.

This policy is scoped only to the domain Sample-image endpoint. Static files,
legacy media, PDFs and other endpoints were not generalized or changed.

## Browser handling

- fetch occurs only after an explicit `Ver imagen` action;
- no preload, prefetch, hidden image, automatic retry, service worker, Cache
  Storage, IndexedDB, localStorage, sessionStorage, Base64 or offline copy is
  used;
- the Blob query has `gcTime: 0` and disappears after its last viewer observer;
- each Blob object URL is revoked on close, Sample change and unmount;
- no Download button, filename generation or export workflow is provided.

Normal browser capabilities such as context-menu save, operating-system
screenshots, or a user photographing the display cannot be reliably prevented
by client code. Phase 8D does not add harmful fake controls such as disabled
right-click, keyboard blocking, or overlays. The security boundary remains
authenticated, authorized delivery plus the future audit requirement.

`CACHE_CONTROL_BEFORE = ABSENT`

`CACHE_CONTROL_AFTER = private, no-store`

`CACHE_POLICY_STATUS = PASS`

`PUBLIC_CACHE_ALLOWED = NO`
