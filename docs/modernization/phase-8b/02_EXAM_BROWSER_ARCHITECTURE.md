# Phase 8B Exam Browser architecture

## Ownership and data flow

```text
/app/exams                  -> ExamListPage -> useExams -> getExams
/app/exams/:examId          -> ExamDetailPage -> useExam -> getExam
getExams/getExam            -> centralized apiRequest -> /api/v1/exams/*
API selector/serializer     -> sole authorization and contract authority
```

`SessionGate`, `CompanyGate`, `AppShell`, the QueryClient, and the native
same-origin fetch client remain Phase 8 foundation. The company context labels
the shell; it is not used to filter records or make an authorization decision.

## Feature modules

| Module | Responsibility |
| --- | --- |
| `features/exams/types.ts` | consumed list/detail/filter/sample fields and ordering allowlist |
| `features/exams/api.ts` | list/detail URL and query construction through `apiRequest` |
| `features/exams/hooks.ts` | TanStack Query ownership and stable list/detail keys |
| `ExamListPage.tsx` | URL-backed search, ordering, pagination and list states |
| `ExamDetailPage.tsx` | read-only summary, narratives, Samples, Patient link and legacy seam |

List query keys are `['exams', 'list', filters]`; detail keys are
`['exams', 'detail', examId]`. `keepPreviousData` preserves the local list
while a page/filter query changes. No mutation, invalidation, feature store,
context, repository, reducer, or direct raw fetch was added.

## Presentation and reuse

The smallest shared extraction is `shared/components/Pagination.tsx`, now used
by Patient List and Exam List. Date formatting moved unchanged in behavior to
`shared/format/date.ts` for Patient and Exam detail/list use. No data-grid or
design-system abstraction was introduced.

## Boundaries

React owns only Exam list and read-only detail. Django continues to own Exam
start/create, Sample mutations, capture, reporting, media, and WebSocket UI.
The detail link `/exam/stream/detailExams/{id}/` is an inspected, same-origin
legacy route protected by the existing actor-scoped selector.

The frontend does not type or use `report_url` or `image_url`, derive storage
paths, persist clinical data, log payloads, render raw HTML, or infer fields
from models. Known route patterns plus numeric IDs are the only internally
constructed navigation targets.

`EXAM_BROWSER_ARCHITECTURE_STATUS = PASS`
