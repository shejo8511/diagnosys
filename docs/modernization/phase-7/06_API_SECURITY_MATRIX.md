# Phase 7 API security matrix

Legend: `ALLOW` means within that actor's established scope; `404` is the
anti-enumeration result for absent/cross-tenant resources; `403` is missing
session/CSRF or a non-resource permission denial; `N/A` is unsupported.

| Method/path | Operation | Anonymous | Company A user | Company B user | Superuser |
| --- | --- | --- | --- | --- | --- |
| `GET /api/v1/auth/csrf/` | CSRF bootstrap | ALLOW | ALLOW | ALLOW | ALLOW |
| `POST /api/v1/auth/session/` | session create | ALLOW with CSRF + valid credentials | same | same | same |
| `DELETE /api/v1/auth/session/` | session delete | 403 | ALLOW own + CSRF | ALLOW own + CSRF | ALLOW own + CSRF |
| `GET /api/v1/users/current/` | current user | 403 | ALLOW self | ALLOW self | ALLOW self |
| `POST /api/v1/users/{id}/password/` | managed password action | 403 | self ALLOW; B 404 | self ALLOW; A 404 | ALLOW any user |
| `GET /api/v1/company/current/` | current Company | 403 | A ALLOW | B ALLOW | own linked Company or 404 |
| `PATCH /api/v1/company/current/` | update Company/User | 403 | A ALLOW + CSRF | B ALLOW + CSRF | own linked Company or 404 |
| `GET /api/v1/patients/` | list | 403 | A only | B only | platform scope |
| `POST /api/v1/patients/` | get/create | 403 | Company A derived + CSRF | Company B derived + CSRF | current linked Company required |
| `GET /api/v1/patients/{id}/` | detail | 403 | A ALLOW; B 404 | B ALLOW; A 404 | platform scope |
| `GET /api/v1/exams/` | list | 403 | A only | B only | platform scope |
| `POST /api/v1/exams/start/` | start/reuse | 403 | Company A derived + CSRF | Company B derived + CSRF | current linked Company required |
| `GET /api/v1/exams/{id}/` | detail/samples | 403 | A ALLOW; B 404 | B ALLOW; A 404 | platform scope |
| `POST /api/v1/exams/{id}/report-state/` | sample/report action | 403 | A graph only + CSRF | B graph only + CSRF | platform scope + coherent graph |
| `POST /api/v1/exams/{id}/capture/` | capture action | 403 | A exam only + CSRF | B exam only + CSRF | platform scope + coherent graph |
| `POST /api/v1/exams/{id}/report/` | report action | 403 | A exam only + CSRF | B exam only + CSRF | platform scope |
| `GET /api/v1/exams/{id}/report/file/` | PDF bytes | 403 | A exam only | B exam only | platform scope |
| `GET /api/v1/exams/{id}/samples/{sample}/image/` | sample bytes | 403 | matching A graph only | matching B graph only | matching platform graph |

All mutations additionally fail without a valid CSRF cookie/header pair.
Nested sample access requires both the authorized Exam and a Sample returned by
`samples_for_exam(actor, exam)`. No arbitrary media-path or DELETE endpoint
exists.

`API_SECURITY_MATRIX_STATUS = PASS`
