# Phase 8D clinical-media frontend architecture

## Selected strategy

`AUTHORIZED_BLOB_FETCH` is selected instead of a direct image `src`.

```text
explicit Ver imagen action
  -> short-lived TanStack query, retry false
  -> feature Exam API with examId + sampleId only
  -> central same-origin binary client
  -> HTTP and Content-Type validation
  -> Blob held in memory only while observed
  -> object URL created after commit
  -> accessible inline dialog
  -> revoke URL and evict Blob on close/switch/unmount
```

A direct `<img src>` would preserve same-origin session authentication, but it
would not provide controlled status/error mapping or allow the client to
reject an unexpected successful `Content-Type` before rendering. The Blob
strategy reuses the established central transport and one-shot session-expiry
handling, gives deterministic lifecycle tests, and exposes no storage URL.

## Ownership

| Module | Responsibility |
| --- | --- |
| `src/api/client.ts` | same-origin request, standard error parsing, binary Content-Type validation |
| `features/exams/api.ts` | construct the domain endpoint from numeric Exam/Sample IDs |
| `features/exams/hooks.ts` | disabled-until-mounted media query, no retry, `gcTime: 0` |
| `features/exams/SampleImageViewer.tsx` | loading/error/success UI, accessibility and object-URL lifecycle |
| `features/exams/ExamDetailPage.tsx` | explicit selection, close and focus return within the existing route |

Components do not call `fetch`, consume `image_url`, concatenate `/media/`,
know `MEDIA_ROOT`, or accept a client-supplied path. Blob data stays separate
from `ExamDetail` and `ExamSampleMetadata` JSON types.

## Privacy and lifecycle

The Exam detail request renders metadata first. It does not prefetch, preload,
or create a hidden image. Mounting the viewer after `Ver imagen` is the only
event that enables the binary query. Its query has no automatic retry and
`gcTime: 0`, so the Blob is removed when the viewer loses its last observer.
There is no persistence plugin, storage API, service worker, Base64 conversion,
download action, or clinical logging.

The object URL is assigned to the image only after the component commits.
Effect cleanup revokes the exact URL on Sample replacement and unmount; closing
the viewer unmounts it. This effect-based creation is safe under React strict
mode's development setup/cleanup cycle.

## Error and accessibility model

- 401 or authentication-required 403 uses the existing global SessionGate
  redirect callback once;
- 403, 404, and missing file use the neutral `Imagen no disponible.` state;
- network and 5xx states are sanitized and may be retried explicitly;
- unexpected successful Content-Type is denied and cannot be retried into the
  image element without a new request;
- raw backend bodies, storage values, and transport causes are not shown.

The lightweight inline viewer uses dialog semantics with a labelled heading,
a visible Close button, focus on that control when opened, Escape close, and
focus return to the triggering `Ver imagen` button. Alternative text is
`Muestra del examen`; it contains no Patient name or identifier.

No top-level route or runtime dependency is added. The viewer remains
contextual to `/app/exams/:examId` and does not implement capture, mutation,
reporting, download, annotation, image processing, or fake copy protections.

`CLINICAL_MEDIA_STRATEGY = AUTHORIZED_BLOB_FETCH`

`CLINICAL_MEDIA_FRONTEND_ARCHITECTURE_STATUS = ADOPTED`
