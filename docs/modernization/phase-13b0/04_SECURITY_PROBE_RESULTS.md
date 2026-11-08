# Security proof scope and result authority

The existing bounded harness is renamed to `test_twisted_security_fixes.py`;
only its exact version assertion and RC-specific naming change. Protocol
payloads, assertions, bounds and timeouts are preserved.

Required runtime proof includes HTTP bare CR/LF/NUL rejection, Telnet bounded
subnegotiation, IMAP negative literals, XML/XMPP bounds, IRC line bounds and
IMAP wildcard/ReDoS correction. The live Daphne request-smuggling tripwire
requires zero second-request dispatches. The real WebSocket probe checks
authorized operation and denies anonymous, cross-tenant and untrusted origins.

At least 26 unique runtime cases must pass, with no skipped, failed or errored
case. The dependency gate validates the mandatory case names as well as counts.
There is no increased timeout or retry of a failed probe.

Actual exact-tree counts and case outcomes are recorded externally in
`09_runtime_probe_results.json` and `10_daphne_channels_results.json`, bound to
the staged manifest. This document does not predeclare those commands PASS.

## Current Phase 13B.0D resource and PDF proof

Before changing the canonical dependency pins, the isolated candidate passed
58 optional-background/resource-policy tests, the existing 89 reporting tests,
13 upstream PDF compatibility tests, 7 fresh-process import-boundary tests,
26 Twisted runtime probes and the bounded Autobahn Brotli probe. These are
pre-staging observations, not substitutes for the required exact-index rerun.

Only MEDIA_ROOT is required by the actual report template: company/exam logos
and selected examination images. There is no static-file, remote-resource,
external font or signing requirement. The renderer constructs a function-local
`ResourceAccessPolicy.server` and passes it directly to `pisaDocument`.
Remote access, private networks, access outside media and remote PDF backgrounds
are disabled; no extra root or permissive fallback is installed.

The server limits remain 20 MiB per resource/local file, 25,000,000 image pixels,
100 resources, 50 MiB total resources, 10 seconds per fetch, 60 seconds per
render, 10 MiB source document and depth 200. Tests use sparse files, an image
header and bounded accounting instead of large decoded fixtures. Invalid roots
fail closed. A RenderLimitError follows the existing None/ReportGenerationError
path; the API returns its existing sanitized invalid-state response before a
report file or exam report URL can be updated.

Empty logos omit their CSS declaration and header image. Nonempty paths retain
resolver behavior. Valid images are proved through PDF image objects, not merely
nonempty PDF bytes. Traversal, symlink escape, file URIs, source/settings/SQLite,
unused static roots and remote URLs are denied. Network tests observe zero DNS
or connection attempts. Synthetic fixtures are located under temporary media;
no real clinical files or application policy roots are broadened for tests.

Unsigned reports load xhtml2pdf without loading its now-optional signing stack.
All existing cold URLconf, health and non-report import assertions remain.
The exact-index case receipts and final receipt determine the final result.
