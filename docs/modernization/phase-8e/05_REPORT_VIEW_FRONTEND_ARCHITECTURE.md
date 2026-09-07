# Phase 8E report-view frontend architecture

## Selected strategy

Phase 8E reuses the Phase 8D `AUTHORIZED_BLOB_FETCH` strategy and renders the
validated PDF in a native titled `iframe`.

```text
explicit Ver informe
  -> short-lived report query, retry false
  -> getExamReportFile(examId)
  -> existing central apiBlobRequest
  -> same-origin GET + standard auth/error parsing
  -> require application/pdf
  -> in-memory Blob
  -> object URL
  -> native iframe
  -> revoke and evict on close/route change/unmount
```

No second fetch wrapper, PDF parser, rendering library, feature store or new
route is introduced. The iframe is chosen over `object` so the exact CSP
surface is `frame-src blob:` and surrounding accessibility can use a stable
title and dialog heading.

## Ownership and lifecycle

| Module | Responsibility |
| --- | --- |
| `features/exams/api.ts` | construct `/exams/{examId}/report/file/` from a positive integer |
| `features/exams/hooks.ts` | on-mount report query, retry false, `gcTime: 0` |
| `features/exams/ExamReportViewer.tsx` | PDF error/loading/success UI and object-URL/focus lifecycle |
| `features/exams/ExamDetailPage.tsx` | explicit action and route-bound selection |

The Blob stays separate from Exam JSON types and is not prefetched. The report
viewer is absent until the user acts. Its selection is paired to the current
Exam ID so navigation cannot reopen or fetch a report for another Exam. On
close or route change the viewer unmounts, its iframe source is removed, its
object URL is revoked and the zero-GC query is evicted.

## Read-only and error boundaries

Only the GET report/file endpoint is reachable through this feature. Report
generation, report-state, capture and Sample writes are not referenced.
Authentication-required errors reuse the one-shot global session behavior;
403/404 use `Informe no disponible.`; network and 5xx allow explicit retry;
unexpected successful media types are denied before iframe assignment.

The surrounding non-modal dialog has a labelled heading, visible Close button,
Escape behavior, focus on open and focus return to `Ver informe`. The iframe
title is `Informe clínico del examen` and contains no Patient PII.

`REPORT_VIEW_STRATEGY = AUTHORIZED_BLOB_FETCH_NATIVE_IFRAME`

`REPORT_VIEW_FRONTEND_ARCHITECTURE_STATUS = ADOPTED`
