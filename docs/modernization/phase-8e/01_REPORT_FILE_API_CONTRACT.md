# Phase 8E report-file API contract

## Resource contract

`GET /api/v1/exams/{exam_id}/report/file/` is the only API v1 read resource
for an already-generated Exam report. The route accepts one positive integer
Exam identifier. It accepts no URL, filename, query parameter, storage value,
or filesystem path.

```text
authenticated actor
  -> get_exam_for_actor(actor, examId)
  -> tenant/platform-scoped Exam
  -> server-owned exam_url
  -> normalized file constrained below MEDIA_ROOT
  -> PDF stream
```

Normal and staff actors remain tenant-scoped; staff alone gains no broader
access. The established superuser policy remains platform-wide. Cross-tenant,
missing and unauthorized Exams resolve through the same neutral 404 category.
`_resource_path` rejects empty values, absent/non-file targets, the media root
itself and traversal outside `MEDIA_ROOT`.

## Observed pre-change response

| Property | Behavior before Phase 8E |
| --- | --- |
| authorized existing report | 200 streaming `FileResponse` |
| Content-Type | explicit `application/pdf` |
| Content-Length | exact remaining seekable-file byte length |
| Content-Disposition | inline with `path.name` |
| Cache-Control | absent: `CLINICAL_REPORT_CACHE_POLICY_GAP` |
| Pragma / Expires | absent |
| ETag / Last-Modified | absent |
| X-Content-Type-Options | `nosniff` from `SecurityMiddleware` |
| anonymous | 403 standard `authentication_required` JSON; no PDF bytes |
| foreign/missing Exam | neutral 404 `not_found` |
| no `exam_url`, missing file, unsafe stored traversal | neutral 404 `not_found` |
| filesystem path in response | none |

The generation service builds its filename from Exam ID, Patient
identification, Exam type and date. Passing that basename through
`Content-Disposition` discloses unnecessary Patient identification and
storage naming semantics to the browser:

`REPORT_FILENAME_PRIVACY_GAP = CONFIRMED_PRE_CHANGE`

The API detail representation already returns a domain `report_url` or null,
but Phase 8E deliberately does not consume an arbitrary response URL. React
continues to construct the known report endpoint from `examId` only. Because
no separate boolean is needed, the action is available contextually and a
non-generated report is handled as neutral 404 on explicit demand.

## Narrow response-header hardening

Phase 8E will make only this response-header adjustment:

```text
Cache-Control: private, no-store
Pragma: no-cache
Content-Disposition: inline; filename="clinical-report.pdf"
```

The authorized bytes, PDF media type, Content-Length, resource lookup,
tenant/superuser policy, status semantics, report generation service, schema
and storage do not change. Dedicated tests and the full security gate are
required.

`ARBITRARY_REPORT_PATH_ACCEPTED = NO`

`REPORT_FILE_API_CONTRACT_STATUS = REVIEWED`
