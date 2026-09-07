# Phase 8E report PDF CSP requirements

Phase 8E selects a native HTML `iframe` whose `src` is an in-memory Blob URL.
The precise new production CSP requirement is therefore:

```text
frame-src blob:;
```

The viewer does not use `<object>` or `<embed>`, so Phase 8E does not require
`object-src blob:`. A future policy may keep `object-src 'none'` unless another
reviewed application feature requires it. The established image directive
remains:

```text
img-src 'self' blob:;
```

The surrounding application still needs `default-src 'self'`,
`script-src 'self'`, `style-src 'self'`, and `connect-src 'self'` as applicable
to the reviewed production topology. `blob:` must not be added broadly to
script, connect, or default sources.

The report is fetched through the authenticated same-origin API and validated
as `application/pdf` before the Blob URL is created. The Blob reference is
assigned to one titled iframe and revoked on close/unmount. PDF bytes are not
converted to a Base64 or `data:` URL.

Final CSP still depends on the reverse proxy, static/legacy deployment and a
report-only enforcement rollout. It is not enabled or modified in Phase 8E.

`PDF_CSP_REQUIREMENT = frame-src blob:`

`BLOB_REQUIRED = YES`

`DATA_URL_REQUIRED = NO`

`FINAL_CSP_IMPLEMENTED = NO`
