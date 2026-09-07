# Phase 7 API endpoint catalog

All domain operations use SessionAuthentication, authenticated-by-default
permissions and JSON unless the row states the explicit bootstrap exception or
binary output. Mutation rows require CSRF. Future audit events are identified
but not implemented in this phase.

| Method/path | Domain/use case | Input | Output | Status | Pagination/filter | Service/selector | Future audit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `GET /api/v1/auth/csrf/` | Identity / CSRF bootstrap | none | masked CSRF token + cookie | 200 | none | Django CSRF | No |
| `POST /api/v1/auth/session/` | Identity / login | username, write-only password | current User | 200, 400/403 | none | Django auth/session | Yes |
| `DELETE /api/v1/auth/session/` | Identity / logout | none | empty | 204, 403 | none | Django session | Yes |
| `GET /api/v1/users/current/` | Identity / current actor | none | User safe fields | 200, 403 | none | request actor | No |
| `POST /api/v1/users/{id}/password/` | Identity / managed password | password + confirmation, write-only | safe managed User | 200, 400/403/404 | none | password service / manageable-user selector | Yes |
| `GET /api/v1/company/current/` | Company / current context | none | explicit Company profile/location/plan | 200, 403/404 | none | company selector | No |
| `PATCH /api/v1/company/current/` | Company / profile update | optional `company`/`user` fields; no logo/owner | updated Company | 200, 400/403/404 | none | company update service + selectors | Yes |
| `GET /api/v1/patients/` | Patient / scoped list | `search`, allowlisted `ordering`, page/page_size | bounded page of Patients | 200, 400/403 | 20 default, 100 max | patient selector | No |
| `POST /api/v1/patients/` | Patient / get-or-create | identification, full_name, birthday | Patient; Company omitted/derived | 201 new, 200 reused, 400/403/409 | none | patient service + Company/Patient selectors | Yes |
| `GET /api/v1/patients/{id}/` | Patient / detail | id path | Patient | 200, 403/404 | none | patient detail selector | No |
| `GET /api/v1/exams/` | Exam / scoped list | `search`, allowlisted `ordering`, page/page_size | bounded Exam summaries | 200, 400/403 | 20 default, 100 max | exam selector | No |
| `POST /api/v1/exams/start/` | Exam / start-reuse | demographics + type_exam_id; no Company | Exam detail | 200, 400/403/409 | none | start-exam service | Yes |
| `GET /api/v1/exams/{id}/` | Exam / detail | exam id | Exam narrative + authorized Samples | 200, 403/404 | none | exam/sample selectors | No |
| `POST /api/v1/exams/{id}/report-state/` | Sample/Exam action | selected IDs, diagnostic map/narrative | updated Exam detail | 200, 400/403/404 | none | report-state service | Yes |
| `POST /api/v1/exams/{id}/capture/` | Capture action | base64 image data URL | created Sample + domain image URL | 201, 400/403/404 | request memory bound | capture service | Yes |
| `POST /api/v1/exams/{id}/report/` | Reporting action | none | exam id, filename, authorized report URL | 200, 403/404/409 | none | report service | Yes |
| `GET /api/v1/exams/{id}/report/file/` | Reporting / PDF delivery | exam id | PDF stream | 200, 403/404 | none | exam selector | Yes (access) |
| `GET /api/v1/exams/{id}/samples/{sample}/image/` | Sample / image delivery | coherent exam/sample IDs | image stream | 200, 403/404 | none | exam/sample selectors | Yes (access) |

`ENDPOINT_OPERATIONS = 18`

`READ_OPERATIONS = 9`

`WRITE_OPERATIONS = 6`

`DOMAIN_ACTION_OPERATIONS = 3`

Unsupported methods return 405. No DELETE resource, generic CRUD router,
unversioned v1 business alias or arbitrary path media endpoint exists.
