# Security and contract test matrix

Focused tests cover:
- owner, superuser, anonymous, staff and cross-tenant boundaries;
- 404 equivalence for foreign/absent IDs, read-only/unknown relationship fields;
- missing/malformed/weak/wildcard/multiple/stale/current If-Match;
- new ETag and unit revision increment; exact no-op row preservation;
- same-Company 409 and allowed cross-Company identifier match;
- date validation and derived age, unchanged related Exam/Sample/media;
- CSRF denial/success, generated request ID and stable JSON representation;
- mandatory audit rollback, field-name-only metadata, no denied/no-op success events;
- quota sharing across Patients, effective Company for superusers, exact
  Retry-After/reset, privacy-key construction and fail-closed limiter outage;
- independent-connection PATCH/PATCH, create/PATCH and create/create races;
- domain validation independently of HTTP and privacy metadata rejection.

No expected security behavior is marked xfail. Actual results belong in
11_REGRESSION_RESULTS.md and the external receipts, not this design matrix.
