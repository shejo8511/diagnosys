# Phase 13C — React list search and ordering

The existing visual language, table, Patient creation link and detail-to-edit
navigation remain. A visible label, Buscar, Limpiar and labelled ordering select
extend the list. Search occurs only on explicit button or Enter submission;
typing issues no request. Ordering and pagination resubmit the last submitted
term, not an edited but unsubmitted draft. Sorting resets the page to one.

Draft, submitted term, ordering, page and search results live in a focused
mounted controller. No query or mutation cache stores the term; no browser
storage, analytics or logging is added. All search requests use the centralized
Patient API adapter and the shared CSRF/client infrastructure.

A new search cancels the prior request. Clear erases search state, restores the
default order and ordinary list, and returns focus to the search field. Unmount
and session changes abort pending work; completion after abort/session change
cannot restore results. Cancellation during CSRF bootstrap prevents the POST.
There are no optimistic changes, automatic retries or automatic resubmissions.

The ordinary list still uses the existing GET pagination adapter, with optional
allowlisted ordering and no Patient term. Page/order now remain in component
memory as authorized; the UI does not serialize list state into router URLs.

Recoverable failures preserve the draft, re-enable Buscar and focus a safe error
summary. 429 feedback uses only the validated Retry-After. Session expiry clears
search state under the existing session lifecycle. Loading/count/empty feedback
is announced; keyboard controls and existing table semantics remain. Responsive
styles reuse the existing controls and spacing. Accessibility evidence is bounded
validation, not a claim of comprehensive WCAG certification.
