# Phase 8D clinical-media view migration

React Exam Detail at `/app/exams/:examId` now keeps Sample metadata visible and
adds one read-only `Ver imagen` action per Sample. No image is requested during
the detail load. The action mounts a contextual inline viewer and calls only:

```text
GET /api/v1/exams/{examId}/samples/{sampleId}/image/
```

The detail representation still does not type or consume `image_url` or a
storage field. The absence of a separate availability boolean means every
authorized Sample offers the action; an absent backing file is resolved by the
domain endpoint as the same neutral 404 as any unavailable resource.

## Viewer behavior

- visible loading, success, unavailable, network, server and safe-type states;
- allowlisted `image/jpeg` only, with no MIME sniffing;
- generic alternative text and a labelled non-modal dialog;
- close button, Escape close, initial close-button focus and trigger focus
  return;
- explicit retry only for network/5xx states;
- fit-to-container presentation with no image processing;
- exact Blob URL cleanup and immediate query garbage collection.

Selection is stored as an `{examId, sampleId}` pair. A route change can never
reuse a Sample selection against a different Exam or fetch media without a new
action.

## Deliberately unchanged

There is no new route, capture/camera/video/canvas, upload, selection, edit,
delete, replace, report generation, PDF, download, annotation, zoom package,
Patient update, Exam create, WebSocket UI, template removal, model/migration,
or runtime dependency. Legacy clinical workflows and links remain available.

`CLINICAL_MEDIA_VIEW = REACT_READ_ONLY`

`CLINICAL_MEDIA_VIEW_MIGRATION_STATUS = PASS`
