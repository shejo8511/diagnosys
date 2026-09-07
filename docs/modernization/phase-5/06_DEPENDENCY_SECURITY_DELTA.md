# Phase 5 dependency security delta

## Audit method

The final, clean `.venv-phase5-verify` environment was audited from its Python
3.13 site-packages with the isolated `pip-audit==2.10.1` tool and the ESMS
vulnerability service. The audit tool is not installed in the application
environment. `pip check` also reports no broken requirements.

The Phase 4 figures below are the frozen historical snapshot. The Phase 5 row
is a new live-feed result and therefore must not be used to infer that an
advisory vanished merely because the feed renamed or normalized it. Resolution
is established by exact installed versions plus the zero-finding final audit.

| Scope | Critical | High | Medium | Low | Unrated | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Phase 4 complete environment | 5 | 53 | 68 | 8 | 1 | 135 |
| Phase 5 final runtime + test environment | 0 | 0 | 0 | 0 | 0 | 0 |
| Delta | -5 | -53 | -68 | -8 | -1 | -135 |

`pip-audit`: **No known vulnerabilities found**.

## Phase 4 Critical/High reconciliation

Every Phase 4 Critical/High record is represented below. `Records` preserves
duplicate audit records for the same advisory ID, so the table reconciles to
exactly 5 Critical plus 53 High findings. “Direct/transitive” describes the
Phase 4 relationship.

| Package | Old | Final | Direct/transitive | Severity | Advisory records | Records | Resolution |
| --- | --- | --- | --- | --- | --- | ---: | --- |
| daphne | 3.0.2 | 4.2.3 | DIRECT | HIGH | PYSEC-2026-213 | 1 | Fixed in the supported Daphne 4 Stage A upgrade. |
| click | 8.1.8 | ABSENT | TRANSITIVE | HIGH | PYSEC-2026-2132 | 1 | Removed from the final PDF/runtime closure; no application dependency. |
| cryptography | 41.0.7 | 50.0.1 | TRANSITIVE | HIGH | PYSEC-2024-225 (2), PYSEC-2026-1283, PYSEC-2026-2141, PYSEC-2026-3553, GHSA-537c-gmf6-5ccf | 6 | Upgraded with the Daphne/TLS closure in Stage A. |
| Django | 5.1.4 | 5.2.17 | DIRECT | CRITICAL | PYSEC-2025-106 (2), PYSEC-2025-108 (2) | 4 | Fixed by the explicit Django 5.2 LTS Stage C target. |
| Django | 5.1.4 | 5.2.17 | DIRECT | HIGH | PYSEC-2025-105 (2), PYSEC-2025-107 (2), PYSEC-2025-109 (2) | 6 | Fixed by the explicit Django 5.2 LTS Stage C target. |
| lxml | 5.1.0 | 6.1.2 | TRANSITIVE | HIGH | PYSEC-2026-87 (2) | 2 | Upgraded in the validated PDF closure. |
| Pillow | 10.2.0 | 12.3.0 | DIRECT | HIGH | PYSEC-2026-1793; PYSEC-2026-2253 (2); PYSEC-2026-2255 (2); PYSEC-2026-2256 (2); PYSEC-2026-2254 (2); PYSEC-2026-3453 (2); PYSEC-2026-3451 (2); PYSEC-2026-3454; PYSEC-2026-3495; PYSEC-2026-3496; PYSEC-2026-3493 | 17 | Fixed by Pillow 12.3.0 after PDF and capture regressions passed. |
| pyasn1 | 0.6.1 | ABSENT | TRANSITIVE | HIGH | PYSEC-2026-1810 (2), PYSEC-2026-2263 (2), PYSEC-2026-3457, PYSEC-2026-3456, PYSEC-2026-3455 (2) | 8 | Updated to 0.6.4 during Stage A, then eliminated from the final resolved closure because it was no longer required. |
| pyOpenSSL | 23.3.0 | 26.4.0 | TRANSITIVE | CRITICAL | PYSEC-2026-2269 | 1 | Fixed in the supported Daphne/TLS closure. |
| pypdf | 4.0.0 | 6.16.2 | TRANSITIVE | HIGH | PYSEC-2026-3613, PYSEC-2026-3612 | 2 | Fixed by the PDF closure; regression contract passed. |
| urllib3 | 2.4.0 | 2.7.0 | TRANSITIVE | HIGH | PYSEC-2026-141, PYSEC-2026-1998, PYSEC-2026-1994, PYSEC-2026-1996 | 4 | Fixed by the PDF/network closure. |
| sqlparse | 0.5.3 | 0.6.0 | TRANSITIVE | HIGH | PYSEC-2026-3698, PYSEC-2026-3697, PYSEC-2026-3699 | 3 | Fixed alongside Django in Stage C. |
| Twisted | 23.10.0 | 26.4.0 | TRANSITIVE | HIGH | PYSEC-2026-160 (2), PYSEC-2026-1992 | 3 | Fixed in the supported Daphne/TLS closure. |
| **TOTAL** |  |  |  | **5 Critical / 53 High** |  | **58** | **All mapped; zero remains in the final audit.** |

The Phase 4 test-only `pytest==8.3.5` medium finding
(`PYSEC-2026-1845` / CVE-2025-71176 in the later live-feed representation) was
fixed by `pytest==9.1.1`. All Phase 4 Medium, Low, and Unrated records are also
absent from the final live audit after their affected packages were upgraded or
removed; none is suppressed with an ignore flag.

## Final scope disposition

| Scope | Critical | High | Fixable Critical remaining | Fixable High remaining |
| --- | ---: | ---: | ---: | ---: |
| Required runtime | 0 | 0 | 0 | 0 |
| Test | 0 | 0 | 0 | 0 |
| Development/audit tooling in app environment | 0 | 0 | 0 | 0 |

- `ALL_REMAINING_CRITICAL_HIGH_MAPPED = YES` (the remaining set is empty).
- `DEPENDENCY_SECURITY_BLOCKER = RESOLVED_FOR_VERIFIED_LOCK`.
- Future advisory-feed changes still require CI/release-time re-audit; this is
  not a permanent assertion about packages that may receive later advisories.

`DEPENDENCY_SECURITY_DELTA_STATUS = PASS`
