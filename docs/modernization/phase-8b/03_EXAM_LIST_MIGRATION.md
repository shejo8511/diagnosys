# Phase 8B Exam List migration

React now owns `/app/exams` and calls only `GET /api/v1/exams/` through the
central client and TanStack Query.

## Implemented behavior

- page-local loading, empty, sanitized error/retry, data, and background-refresh states;
- backend pagination with default page size 20 and URL-backed `page` state;
- server-side `search` over Patient full name/identification;
- server-side allowlisted ordering by Exam date or update date;
- stable shell/session/company context while list queries load;
- semantic table, navigation, labels, focus behavior, and links;
- detail navigation to the trusted `/app/exams/{id}` pattern.

The page never downloads the full dataset, filters by company in React, sorts
only a current page, stores query/clinical data in browser storage, or exposes
create/edit/delete actions. Search, ordering, and pagination remain visible in
the URL and survive back/forward navigation.

`EXAM_LIST_ROUTE = /app/exams`

`FILTERING = PASS_SERVER_SIDE`

`SORTING = PASS_ALLOWLISTED_SERVER_SIDE`

`EXAM_LIST_MIGRATION_STATUS = PASS`
