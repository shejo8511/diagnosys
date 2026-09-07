# Phase 8E report privacy and cache policy

## Confirmed pre-change gaps

The authorized PDF response had no `Cache-Control`, `Pragma`, `Expires`, ETag,
or Last-Modified policy. It also exposed the storage-derived report basename
through inline Content-Disposition. Current generated names include Patient
identification, so the independent findings are:

```text
CLINICAL_REPORT_CACHE_POLICY_GAP = CONFIRMED
REPORT_FILENAME_PRIVACY_GAP = CONFIRMED
```

The narrowly authorized remediation is:

```text
Cache-Control: private, no-store
Pragma: no-cache
Content-Disposition: inline; filename="clinical-report.pdf"
X-Content-Type-Options: nosniff
```

`private, no-store` disallows intentional public/shared caching and instructs
the browser not to persist the response. The generic inline name preserves
viewing semantics without publishing Patient or storage naming data. Django
continues to calculate Content-Length and `SecurityMiddleware` continues to
supply `nosniff`. No unrelated static/media/PDF route is changed.

## Browser handling

The PDF is fetched only after `Ver informe`, held in a query with `gcTime: 0`,
and displayed through a revocable object URL. It is never placed in local or
session storage, IndexedDB, Cache Storage, a service worker, Base64, a data URL,
or an offline cache. No explicit Download, Print or Share action is added.

Native PDF viewers may expose their own download/print controls and operating
systems permit screenshots. Phase 8E documents this browser behavior rather
than adding ineffective right-click, keyboard or overlay restrictions. The
security boundary remains authenticated domain authorization plus the future
audit trail.

`PUBLIC_CACHE_ALLOWED = NO`

`REPORT_CACHE_POLICY_TARGET = private, no-store`
