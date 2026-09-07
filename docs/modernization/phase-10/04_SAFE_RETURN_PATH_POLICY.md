# Safe return-path policy

Single authority: `shared/config/routes.ts:getSafeReturnPath`.

Accept canonical application pathnames under the configured Vite base
(default `/app/`). Default fallback is `/app/` (React Router may serialize the
equivalent home path as `/app`). Login itself and descendants are rejected to
prevent return loops.

Reject external absolute URLs, protocol-relative URLs, javascript/data schemes,
encoded schemes, encoded pathname bytes, backslashes, control characters,
whitespace, excessive length, paths outside the application prefix and paths
changed by URL normalization (including dot-segment traversal).

Search strings and fragments are discarded, including clinical search terms and
form state. The protected-route redirect captures **pathname only**. A resource
ID in that path remains visible as an intentional deep link; no claim is made
that URLs conceal resource IDs.

The helper revalidates on login entry and navigation. Navigation uses React
Router's basename-relative path, not window location assignment. Authentication
is still enforced by each server endpoint; a valid path grants no authorization.
Unknown but canonical application paths stay within the React error boundary.

20 focused policy cases cover valid patient/exam paths, default home, unsafe
schemes/prefixes/encoding/backslashes, normalization, self-login and query
stripping. Self-login is rejected case-insensitively to match React Router.
Integration cases verify protected expiry, existing-session redirect
and successful login return with the real `/app/` base.
