# Phase 13B — Versioned resource and ETag

The one canonical detail key remains `["patients", "detail", patientId]`; its
value is now `VersionedPatientResource = { patient: Patient; etag: string }`.
Detail consumes `resource.patient`. Update snapshots both values from a fresh
GET on every edit mount. No cached value enables Save during entry loading.
Patient detail GET uses Fetch `cache: "no-store"` as well as React Query
`staleTime: 0`: entry and explicit comparison must bypass the browser HTTP cache,
not only the in-memory query cache. PATCH behavior is unchanged by that option.

`apiRequestWithMetadata<T>` retains the existing same-origin/session transport
and returns typed JSON plus a header allowlist: ETag, Retry-After, X-Request-ID.
It never exposes the raw Response or Set-Cookie to feature components.
`apiRequest<T>` remains compatible with existing callers. ApiError receives
the same narrow metadata; malformed error bodies are not copied into errors.

The Patient adapter requires a non-empty, quoted strong entity tag, rejects
weak/missing/malformed/multiple tags and checks the returned resource ID. The
token's internal content is opaque: no ID, date, lock-version or digest parsing.
PATCH uses the exact accepted ETag as If-Match. Missing/invalid response metadata
does not update confirmed cache state or permit another unverified write.
A successful no-op with the same ETag is valid.

POST Create has no ETag. Its success handler invalidates the exact detail key
and Patient lists instead of inserting an incompatible unversioned Patient.
No second detail key or duplicate clinical cache was introduced.
