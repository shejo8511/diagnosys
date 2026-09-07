# Phase 3D dependency security audit

## Scope and method

The frozen `requirements/baseline.lock.txt` snapshot (SHA-256
`239f2830ecf317f8dc902c08d8c4c21a140f1ddaabe74dc32891036b146394a0`)
was audited on 2026-08-29. `pip check` passed. `pip-audit` 2.10.1 and its CVSS
helper were installed only in an isolated temporary tool directory; the legacy
runtime virtual environment and dependency files were not upgraded or edited.

Advisory severities were normalized from the CVSS vectors returned by OSV.
Two advisories had no usable rating and remain explicitly unrated rather than
being assigned an invented severity.

## Findings

| Severity | Advisory count |
| --- | ---: |
| Critical | 5 |
| High | 61 |
| Medium | 80 |
| Low | 11 |
| Unrated | 2 |
| **Total** | **159** |

Twenty-three locked packages are affected. The other 63 locked packages are
classified `NO_KNOWN_ADVISORY` for this audit snapshot; that classification is
not a guarantee that no undisclosed vulnerability exists.

| Package | Findings | Maximum observed severity |
| --- | ---: | --- |
| click | 1 | High |
| cryptography | 11 | High |
| daphne | 2 | High |
| django | 29 | Critical |
| djangorestframework-simplejwt | 1 | Unrated |
| flask | 2 | Medium |
| flask-cors | 3 | Medium |
| httplib2 | 2 | High |
| idna | 2 | Medium |
| lxml | 2 | High |
| mako | 1 | High |
| pillow | 22 | High |
| pyasn1 | 8 | High |
| pyjwt | 12 | High |
| pyopenssl | 2 | Critical |
| pypdf | 37 | High |
| python-dotenv | 1 | Medium |
| requests | 2 | Medium |
| sqlparse | 5 | High |
| twisted | 4 | High |
| urllib3 | 6 | High |
| werkzeug | 3 | Medium |
| xhtml2pdf | 1 | Medium |

Counts describe advisories, not necessarily independently exploitable paths in
DiagnoSys. Reachability and vendor-fix analysis still need to be done package by
package. Nevertheless, the critical and high findings block a production
release until dependency cleanup, supported-version selection, regression
testing and documented risk disposition are complete.

## Disposition

`DEPENDENCY_AUDIT_STATUS = FINDINGS`

No package was upgraded in Phase 3D. Phase 4 may clean and classify the
dependency surface, but framework/package upgrades must wait for a reviewed
upgrade plan and the protected regression gate. Emergency production use would
require explicit security-owner acceptance for each reachable unresolved
critical/high advisory; there is no such acceptance in this phase.
