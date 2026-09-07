# Phase 8D clinical-media API contract

## Resource contract

`GET /api/v1/exams/{exam_id}/samples/{sample_id}/image/` is the only API v1
resource for a Sample image. Both path parameters are positive Django integer
route values. There is no `/api/v1/media/<path>` route and no request field,
query parameter, or serializer field that accepts a storage or filesystem
path.

```text
authenticated actor
  -> actor-scoped Exam lookup
  -> actor-scoped Sample lookup filtered by that Exam
  -> normalized file constrained below MEDIA_ROOT
  -> binary stream
```

`get_exam_for_actor` and `samples_for_exam` remain the authorization authority.
The client cannot widen either selector. `_resource_path` normalizes the
stored server value, rejects the media root itself, rejects traversal outside
that root, and rejects absent/non-file targets.

## Observed pre-change response

| Property | Behavior before Phase 8D |
| --- | --- |
| authorized existing resource | 200 streaming `FileResponse` |
| Content-Type | `mimetypes` result from the server-owned filename; current Samples resolve to `image/jpeg` |
| Content-Length | exact remaining seekable-file byte length, set by Django `FileResponse` |
| Content-Disposition | inline with the storage-derived basename |
| Cache-Control | absent: `CLINICAL_MEDIA_CACHE_POLICY_GAP` |
| Pragma / Expires | absent |
| X-Content-Type-Options | `nosniff`, supplied by `SecurityMiddleware` |
| authentication | DRF `SessionAuthentication` plus default `IsAuthenticated` |
| anonymous | 403 standard `authentication_required` JSON; no image bytes |
| cross-tenant Exam | neutral 404 `not_found` |
| Exam/Sample mismatch | neutral 404 `not_found` |
| missing Sample or file | neutral 404 `not_found` |
| unsafe stored traversal | neutral 404 `not_found` |

Cross-tenant, mismatched, and nonexistent identifiers deliberately share the
same response category. The frontend must render all resource-unavailable
cases as `Imagen no disponible.` and must not infer tenant ownership.

## Supported format evidence

The current capture service decodes accepted input and always writes
`format="JPEG"` with a `.jpg` filename. A read-only query of the production
Sample table found 4,336 storage references and all 4,336 end in `.jpg`.
Therefore the Phase 8D rendering allowlist is exactly:

```text
image/jpeg
```

This decision does not MIME-sniff bytes and does not claim that unrelated
legacy media files are JPEG-only. A successful response with any other media
type is rejected by the frontend as `unexpected_content_type`; it is never
assigned to an image element.

## Narrow response-header hardening

The endpoint lacks the required clinical privacy cache policy. Phase 8D will
make only this header-level change:

```text
Cache-Control: private, no-store
Pragma: no-cache
Content-Disposition: inline; filename="sample-image.jpg"
```

The generic inline filename prevents the storage-derived basename from being
propagated to the browser. `X-Content-Type-Options: nosniff` remains supplied
by the established security middleware. The authorized bytes, resource
lookup, tenant policy, statuses, schema, models, storage, and business
behavior do not change. Dedicated API tests and the full security gate are
required before this hardening can pass.

`CLINICAL_MEDIA_CACHE_POLICY_GAP = CONFIRMED_PRE_CHANGE`

`ARBITRARY_PATH_ACCEPTED = NO`

`CLINICAL_MEDIA_API_CONTRACT_STATUS = REVIEWED`
