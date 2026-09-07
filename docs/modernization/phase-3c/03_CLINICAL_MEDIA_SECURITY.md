# Phase 3C clinical media security

## Previous exposure

The root URL configuration appended Django's generic `MEDIA_ROOT` static-file
route. A caller who knew `/media/<path>` could open a file without an
authenticated domain-resource lookup. Static frontend assets are separate and
remain on `STATIC_URL`.

## Implemented delivery model

`/media/<path>` now resolves to `exam.media_views.protected_media` in every
settings mode:

```text
authenticated request
  -> canonical path confined below MEDIA_ROOT
  -> database resource referencing that path
  -> tenant-aware resource queryset
  -> existing regular file
  -> FileResponse
```

The database is checked before the filesystem is opened. A path by itself is
never authority. A resolved path equal to or outside `MEDIA_ROOT`, including a
symlink or traversal resolution, returns 404.

## Resource policy

| Stored reference | Authorization source | Owner | Other tenant | Superuser |
| --- | --- | --- | --- | --- |
| `ExamSample.sample_url` | `samples_accessible_by(actor)` | allow | 404 | allow |
| `PatientExam.exam_url` | `exams_accessible_by(actor)` | allow | 404 | allow |
| `Company.logo` | `companies_manageable_by(actor)` | allow | 404 | allow |
| `TypeExam.type_exam_url` | enabled shared catalog | authenticated allow | authenticated allow | allow |

Anonymous requests retain the standard sign-in redirect and return no bytes.
Authenticated but unreferenced, cross-tenant, missing, and traversal paths
return 404. Authorized owner and platform-superuser delivery preserves
streaming file content.

No model, storage backend, media file, object-storage integration, or frontend
static route was changed. Production offload/storage redesign remains a later
phase.
