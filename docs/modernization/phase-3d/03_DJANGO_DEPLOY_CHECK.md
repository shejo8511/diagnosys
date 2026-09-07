# Phase 3D Django deployment check

## Result

`CHECK_DEPLOY = WARN`

`python manage.py check --deploy` was executed with
`exam_core.settings_production` and synthetic, non-secret configuration. It
returned exit code zero and exactly two warnings:

| Check | Disposition | Reason |
| --- | --- | --- |
| `security.W005` | Accepted with deployment justification | `SECURE_HSTS_INCLUDE_SUBDOMAINS=False` until every application and operational subdomain is confirmed HTTPS-only. |
| `security.W021` | Accepted with deployment justification | `SECURE_HSTS_PRELOAD=False` until domain ownership, preload consequences and rollback constraints are approved. |

There were no unexplained Django deploy warnings. The normal Django system
check reported zero issues.

## Why the warnings were not suppressed

HSTS inheritance and browser preload are difficult to reverse and can disable
unprepared subdomains. Phase 3D therefore sets a one-year HSTS lifetime for the
production host but preserves the two warnings as visible deployment gates.
They may be changed only after an infrastructure/DNS inventory and a recorded
approval. They must not be silenced merely to make the command visually clean.

`SECURE_PROXY_SSL_HEADER` also remains unset. If deployment uses a reverse
proxy, the operator must prove that the proxy removes any client-supplied scheme
header before setting the canonical HTTPS header. Therefore:

`PROXY_TRUST_STATUS = REQUIRES_DEPLOYMENT_CONFIGURATION`
