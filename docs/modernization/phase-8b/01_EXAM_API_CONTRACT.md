# Phase 8B Exam API contract review

Reviewed from `exam/api/serializers.py`, `exam/api/views.py`, URL configuration,
DRF field metadata, and Phase 7 API/security tests. Django model fields alone
were not used as the frontend source of truth. Backend source remains
unchanged.

## List response

`GET /api/v1/exams/` returns HTTP 200 JSON:

```text
{
  count: number,
  next: string | null,
  previous: string | null,
  results: ExamSummary[]
}
```

`ExamSummary` fields:

| Field | Contract | Nullable | Phase 8B use |
| --- | --- | --- | --- |
| `id` | integer | no | identifier and trusted route construction |
| `patient.id` | integer | no | patient-detail React link |
| `patient.full_name` | string | no | list/detail presentation |
| `patient.identification` | string | no | list/detail presentation and server search semantics |
| `patient.birthday` | ISO date | yes | contractually received; not displayed in this slice |
| `patient.age` | integer | yes | contractually received; not displayed in this slice |
| `type_exam.id` | integer | no | received but not exposed as technical metadata |
| `type_exam.name` | string | no | list/detail presentation |
| `type_exam.description` | string | no | contractually received; not displayed in this slice |
| `date_exam` | ISO date | yes | list/detail presentation |
| `date_creation` | ISO datetime | yes | contractually received; not displayed in this slice |
| `date_updated` | ISO datetime | yes | server sorting; not displayed in this slice |
| `enabled` | boolean | no | detail state presentation |

Pagination is page-number based: `page`, optional `page_size`, default 20,
maximum 100. Phase 8B does not override `page_size` and never downloads all
records.

Supported server-side filters/order:

- `search`: case-insensitive patient identification or full name;
- `ordering`: exactly `date_exam`, `-date_exam`, `date_updated`, or
  `-date_updated`; default `-date_exam`.

Invalid ordering returns HTTP 400 `validation_error`. Search and ordering are
applied after the authorized Exam selector; React performs no tenant filter.

## Detail response

`GET /api/v1/exams/{exam_id}/` returns the complete `ExamSummary` plus:

| Field | Contract | Nullable | Phase 8B use |
| --- | --- | --- | --- |
| `diagnostic_general` | string | yes | read-only clinical section |
| `exam_reason` | string | yes | read-only clinical section |
| `results` | string | yes | read-only clinical section |
| `additional_procedures` | string | yes | read-only clinical section |
| `samples` | `ExamSample[]` | no | read-only sample metadata |
| `report_url` | absolute/same-origin API URL or null | yes in value | intentionally not typed/rendered/used |

Each `ExamSample` response contains:

| Field | Contract | Nullable | Phase 8B use |
| --- | --- | --- | --- |
| `id` | integer | no | stable list key only |
| `name` | string | no | display |
| `save_date` | ISO date | yes | display |
| `select` | boolean | no | read-only report-selection state |
| `diagnostic` | string | yes | read-only display |
| `date_creation` | ISO datetime | yes | not displayed |
| `date_updated` | ISO datetime | yes | not displayed |
| `enabled` | boolean | no | contractually received; not displayed per sample |
| `image_url` | absolute/same-origin API URL | method-derived | intentionally not typed/rendered/used |

Storage fields `exam_url`, `sample_url`, and `url_folder_sample` are not in the
API. Phase 8B does not consume `report_url` or `image_url`, construct clinical
media paths, or call their resource endpoints. `SAMPLE_IMAGE_UI = DEFERRED`.

## Error and authorization contract

- absent session: 403 with `authentication_required` under the existing DRF
  SessionAuthentication behavior;
- invalid list transport/order/page: 400 standard error envelope;
- absent or cross-tenant Exam detail: identical 404 `not_found`;
- unexpected backend failure: sanitized 500 `server_error`;
- transport failure: frontend `network_error` from the central client.

Tenant list/detail scope comes from `enabled_exams_for_actor` and
`get_exam_for_actor`; nested Samples come from `samples_for_exam`. Company IDs,
storage paths, raw database metadata, credentials, and secrets are absent.

`LIST_RESPONSE = DOCUMENTED`

`DETAIL_RESPONSE = DOCUMENTED`

`FILTERING = AVAILABLE_SERVER_SIDE`

`SORTING = AVAILABLE_ALLOWLISTED_SERVER_SIDE`

`API_CONTRACT_GAP = NONE`

`EXAM_API_CONTRACT_STATUS = PASS`
