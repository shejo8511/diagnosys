# Phase 13C — pre-change baseline

Approved base: `aee6e885a529861754e86b74a0bb5af6189c742d`, tree
`6d562656b4a6ceb1c7ba9fdf5061e02350950b1f`, 84 commits and 676 tracked files.
The canonical workspace was clean with no staged or untracked paths. The Phase
13B branch remains at that commit. Only the local branch
`feature/phase-13c-patient-search-ordering` was created; nothing was published.
The Phase 13B2B, 13C.0 and blocked 13C.1 receipts and declared hashes were checked.

The previous 780 backend / 245 frontend results are historical. Fresh validation
of this candidate is required and is recorded separately.

## Characterization before search implementation

The existing GET list filters `identification` and `full_name` with literal,
case-insensitive substring matching. It performs no query trimming. The new POST
trims request whitespace as explicitly authorized, then uses those same fields
and matching rules. No clinical normalization is added.

Ordering is exactly `full_name`, `-full_name`, `date_updated`, `-date_updated`;
default `-date_updated`, with `pk` as the stable tie breaker. GET pagination is
20 by default, capped at 100 if a client requests page_size. Its existing
count/next/previous/results response and errors remain unchanged. Ordinary list
requests used four SQL queries with one or a full page of results.

Characterization passed before product changes: 22 backend and 10 frontend
tests, including scoped GET search, pagination, staff/superuser boundaries,
list/detail/edit navigation and safe errors. The legacy GET view and detail
update methods are preserved; their regressions are included in new validation.

## Existing consumers

Phase 7's endpoint catalog documents GET search and ordering. API regression
tests consume it. The existing React adapter used GET page navigation without a
Patient search term. Repository inspection does not inventory external clients;
external consumption remains unknown. Legacy GET search is preserved and its
deprecation requires a separate decision.
