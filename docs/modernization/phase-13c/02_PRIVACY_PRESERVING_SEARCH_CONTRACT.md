# Phase 13C — private Patient search contract

`POST /api/v1/patients/search/` requires session authentication and CSRF. The JSON
object accepts only query, ordering and page; unknown keys are rejected without
reflecting their names. Client Company/actor/user/page_size values are forbidden.
The endpoint rejects query-string parameters rather than using them.

Query is a string, trimmed at both ends, with 2–128 characters after trimming.
Ordering uses the existing four-value allowlist and default. Page is a strict
positive JSON integer, not a boolean, string or fraction. Invalid or unavailable
pages return a safe 400 under the existing API error envelope.

The response contains count, page, page_size, total_pages and the existing
Patient list representation. Page size is fixed at 20; an empty result has page
1 and total_pages 1, consistent with the existing UI pagination floor. No next
or previous URL, normalized query, Company identifier or audit metadata is added.

Success and handled error responses include `Cache-Control: private, no-store`,
`Pragma: no-cache` and `Vary: Cookie`. No Patient term is echoed in validation
messages. Patient results themselves are the authorized representation.

The legacy GET endpoint and its query-string search remain unchanged. The new
React search exclusively sends its term in a POST JSON body.
