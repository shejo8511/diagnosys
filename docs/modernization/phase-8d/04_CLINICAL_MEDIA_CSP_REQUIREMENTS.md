# Phase 8D clinical-media CSP requirements

The selected authorized-fetch strategy renders a same-origin response through
a browser-created Blob object URL. A future production CSP therefore needs at
minimum:

```text
default-src 'self';
script-src 'self';
style-src 'self';
connect-src 'self';
img-src 'self' blob:;
```

`blob:` is required only in `img-src`; it must not be added broadly to
`default-src`, `script-src`, or `connect-src`. Phase 8D does not use or require
`data:` for clinical images. Vite development/HMR policy is not a production
policy.

The object URL is an in-memory browser reference, not a server/storage URL.
It is created only after an allowlisted `image/jpeg` response is received,
assigned to one image element, and revoked on close/replacement/unmount.
Content remains protected by the authenticated same-origin API request;
CSP supplements but does not replace backend authorization.

Final CSP depends on the production reverse proxy, static asset topology,
legacy template compatibility and violation-report rollout. It is deliberately
not enabled or modified in this phase.

`IMAGE_CSP_REQUIREMENT = img-src 'self' blob:`

`BLOB_REQUIRED = YES`

`DATA_URL_REQUIRED = NO`

`FINAL_CSP_IMPLEMENTED = NO`
