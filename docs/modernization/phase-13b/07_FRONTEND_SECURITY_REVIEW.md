# Phase 13B — Frontend security review

Writes remain centralized in the Patient API adapter and shared API client.
PATCH uses session credentials, CSRF and the exact accepted If-Match. A runtime
allowlist prevents server-owned or unknown fields being sent. Backend tenant
authorization, optimistic concurrency, duplicate identification and rate limits
remain authoritative and unchanged.

Missing/weak/malformed ETags fail closed. Cached data cannot authorize an edit
before fresh entry verification. A 412 never initiates a fetch or retry. Explicit
comparison and field decisions cannot trigger a PATCH until a separate Save.
Unknown outcomes require checking the current resource before resubmission.
404/409 do not identify another tenant or record. 429 retains the draft and gives
safe wait guidance. Existing one-shot session handling remains in charge of auth.

Architecture tests prohibit raw feature fetch, unsafe HTML, browser storage,
sensitive console logging, backend imports, unapproved write methods and new
runtime dependencies. Source review and baseline hashes additionally constrain
all changes to the authorized frontend/docs paths; no backend, migration,
requirements, dependency manifest or npm lock change is intended.

This review is not production approval. The separately committed Phase 13B.0E
base uses stable Twisted 26.10.0 and its approved dependency/report policy. The
former RC review checkpoint and deadline are historical, not an active exception.
Unknown audit, metadata or provenance outcomes still cannot count as zero
advisories. Phase 13B.2 changes no dependency or security/report policy.

Phase 13B.1B's fresh npm audit found zero critical, zero high, ten moderate and
zero low vulnerabilities. Moderate findings remain OPEN_NONBLOCKING for this
candidate validation; the exact-tree audit must record its own actual result.
Image-format allowlist, TLS revocation and GitHub Support cleanup remain open.
The final architecture/privacy scan and synthetic-fixture adjudication must
bind to the exact staged tree in the external Phase 13B.2 receipt.
