# HSTS decision package

Current and unchanged: `SECURE_HSTS_SECONDS=31536000`,
`SECURE_HSTS_INCLUDE_SUBDOMAINS=False`, `SECURE_HSTS_PRELOAD=False`.
Nginx owns the public header `max-age=31536000`; equivalent upstream header is
hidden to prevent duplicates. Local tests check these exact values.

Recommendation: KEEP CURRENT. No evidence establishes that every present and
future subdomain supports HTTPS, or that an owner accepts preload consequences.
W005/W021 remain explicitly accepted, not suppressed or treated as resolved.

Benefit: browsers that received the header keep using HTTPS. Risk: a certificate
or TLS outage cannot be fixed for those clients by offering HTTP. Clearing the
header later requires clients to receive the change over working HTTPS; cached
policies expire on client schedules, not at the instant of server rollback.

ENABLE_INCLUDE_SUBDOMAINS_LATER requires complete subdomain inventory, valid
HTTPS coverage (including delegated services), ownership agreements, monitoring
and an outage plan. CONSIDER_PRELOAD_LATER additionally requires a separate
review of preload eligibility, inclusion/removal timelines and browser impact.
Do not submit this domain to a preload list or change either flag automatically.

FINAL_MANUAL_DECISION=OPEN. Owner: Security + domain/deployment owner. Evidence:
signed keep/change decision, domain inventory and accepted rollback limitations.
Keeping the existing values is a valid final decision; enabling both is not a
release requirement.
