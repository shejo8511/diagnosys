# Phase 4 dependency security delta

## Audit basis

The same isolated `pip-audit 2.10.1` tool used in Phase 3D audited the exact
`requirements/phase4.lock.txt` snapshot installed in `.venv-phase4`. The lock
hash matches the sorted environment freeze. No audit package was installed into
the application environment and no dependency was upgraded.

Phase 3D audited 86 historical packages and reported 159 findings. The clean
Phase 4 environment has 61 application/test packages. Thirty-one historical
packages are absent and six test-tool packages are newly represented in the
exact lock. The test-only pytest advisory is kept separate below so the runtime
delta remains comparable.

## Severity delta

| Scope | Critical | High | Medium | Low | Unrated | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Phase 3D historical lock | 5 | 61 | 80 | 11 | 2 | 159 |
| Phase 4 comparable runtime set | 5 | 53 | 67 | 8 | 1 | 134 |
| Phase 4 complete test environment | 5 | 53 | 68 | 8 | 1 | 135 |
| Runtime delta | 0 | -8 | -13 | -3 | -1 | -25 |

The extra complete-environment medium finding is `PYSEC-2026-1845` in
`pytest==8.3.5`, fixed in 9.0.3. It has CVSS 3.1 score 6.8 and is local/test-only;
it targets `PHASE_5_DEPENDENCY_UPGRADE`. Pytest was not part of the Phase 3D
runtime lock, so it is not counted as a regression in the comparable runtime
row.

Removed affected packages account for 8 high, 13 medium, 3 low and 1 unrated
findings: the unused JWT, Flask, Google/HTTP, Alembic/Mako and dotenv stacks.
No critical finding disappeared through cleanup.

## Required critical/high findings

Every remaining critical/high finding belongs to an actually required direct
runtime package or a transitive of Django, Channels/Daphne or the frozen PDF
stack. Duplicate advisory identifiers below reflect distinct records returned
and counted by the audit; they are retained so the table reconciles exactly to
5 critical plus 53 high findings.

| Package | Version | Direct/transitive | Required | Severity | Advisory | Fix version | Blocked by | Target phase |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| daphne | 3.0.2 | DIRECT | YES | HIGH | PYSEC-2026-213 | 4.2.2 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| click | 8.1.8 | TRANSITIVE | YES | HIGH | PYSEC-2026-2132 | 8.3.3 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| cryptography | 41.0.7 | TRANSITIVE | YES | HIGH | PYSEC-2024-225 | 42.0.4 | frozen Phase 4 compatibility baseline | PHASE_5_DEPENDENCY_UPGRADE |
| cryptography | 41.0.7 | TRANSITIVE | YES | HIGH | PYSEC-2024-225 | 42.0.4 | frozen Phase 4 compatibility baseline | PHASE_5_DEPENDENCY_UPGRADE |
| cryptography | 41.0.7 | TRANSITIVE | YES | HIGH | PYSEC-2026-1283 | 42.0.0 | frozen Phase 4 compatibility baseline | PHASE_5_DEPENDENCY_UPGRADE |
| cryptography | 41.0.7 | TRANSITIVE | YES | HIGH | PYSEC-2026-2141 | 46.0.5 | frozen Phase 4 compatibility baseline | PHASE_5_DEPENDENCY_UPGRADE |
| cryptography | 41.0.7 | TRANSITIVE | YES | HIGH | PYSEC-2026-3553 | 49.0.0 | frozen Phase 4 compatibility baseline | PHASE_5_DEPENDENCY_UPGRADE |
| cryptography | 41.0.7 | TRANSITIVE | YES | HIGH | GHSA-537c-gmf6-5ccf | 48.0.1 | frozen Phase 4 compatibility baseline | PHASE_5_DEPENDENCY_UPGRADE |
| django | 5.1.4 | DIRECT | YES | HIGH | PYSEC-2025-105 | 4.2.24, 5.1.12, 5.2.6 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| django | 5.1.4 | DIRECT | YES | CRITICAL | PYSEC-2025-106 | 4.2.25, 5.1.13, 5.2.7 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| django | 5.1.4 | DIRECT | YES | HIGH | PYSEC-2025-107 | 4.2.26, 5.1.14, 5.2.8 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| django | 5.1.4 | DIRECT | YES | CRITICAL | PYSEC-2025-108 | 4.2.26, 5.1.14, 5.2.8 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| django | 5.1.4 | DIRECT | YES | HIGH | PYSEC-2025-109 | 4.2.27, 5.1.15, 5.2.9 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| django | 5.1.4 | DIRECT | YES | HIGH | PYSEC-2025-107 | 4.2.26, 5.1.14, 5.2.8 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| django | 5.1.4 | DIRECT | YES | HIGH | PYSEC-2025-109 | 4.2.27, 5.1.15, 5.2.9 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| django | 5.1.4 | DIRECT | YES | CRITICAL | PYSEC-2025-108 | 4.2.26, 5.1.14, 5.2.8 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| django | 5.1.4 | DIRECT | YES | CRITICAL | PYSEC-2025-106 | 4.2.25, 5.1.13, 5.2.7 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| django | 5.1.4 | DIRECT | YES | HIGH | PYSEC-2025-105 | 4.2.24, 5.1.12, 5.2.6 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| lxml | 5.1.0 | TRANSITIVE | YES | HIGH | PYSEC-2026-87 | 6.1.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| lxml | 5.1.0 | TRANSITIVE | YES | HIGH | PYSEC-2026-87 | 6.1.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-1793 | 10.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-2253 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-2255 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-2256 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-2254 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-3453 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-3451 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-2254 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-2253 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-2256 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-2255 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-3451 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-3453 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-3454 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-3495 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-3496 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pillow | 10.2.0 | DIRECT | YES | HIGH | PYSEC-2026-3493 | 12.3.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pyasn1 | 0.6.1 | TRANSITIVE | YES | HIGH | PYSEC-2026-1810 | 0.6.2 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| pyasn1 | 0.6.1 | TRANSITIVE | YES | HIGH | PYSEC-2026-2263 | 0.6.3 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| pyasn1 | 0.6.1 | TRANSITIVE | YES | HIGH | PYSEC-2026-1810 | 0.6.2 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| pyasn1 | 0.6.1 | TRANSITIVE | YES | HIGH | PYSEC-2026-2263 | 0.6.3 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| pyasn1 | 0.6.1 | TRANSITIVE | YES | HIGH | PYSEC-2026-3457 | 0.6.4 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| pyasn1 | 0.6.1 | TRANSITIVE | YES | HIGH | PYSEC-2026-3456 | 0.6.4 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| pyasn1 | 0.6.1 | TRANSITIVE | YES | HIGH | PYSEC-2026-3455 | 0.6.4 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| pyasn1 | 0.6.1 | TRANSITIVE | YES | HIGH | PYSEC-2026-3455 | 0.6.4 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| pyopenssl | 23.3.0 | TRANSITIVE | YES | CRITICAL | PYSEC-2026-2269 | 26.0.0 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| pypdf | 4.0.0 | TRANSITIVE | YES | HIGH | PYSEC-2026-3613 | 6.14.2 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| pypdf | 4.0.0 | TRANSITIVE | YES | HIGH | PYSEC-2026-3612 | 6.14.1 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| urllib3 | 2.4.0 | TRANSITIVE | YES | HIGH | PYSEC-2026-141 | 2.7.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| urllib3 | 2.4.0 | TRANSITIVE | YES | HIGH | PYSEC-2026-1998 | 2.6.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| urllib3 | 2.4.0 | TRANSITIVE | YES | HIGH | PYSEC-2026-1994 | 2.6.0 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| urllib3 | 2.4.0 | TRANSITIVE | YES | HIGH | PYSEC-2026-1996 | 2.6.3 | frozen Phase 4 compatibility baseline | PDF_MODERNIZATION |
| sqlparse | 0.5.3 | TRANSITIVE | YES | HIGH | PYSEC-2026-3698 | 0.6.0 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| sqlparse | 0.5.3 | TRANSITIVE | YES | HIGH | PYSEC-2026-3697 | 0.6.0 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| sqlparse | 0.5.3 | TRANSITIVE | YES | HIGH | PYSEC-2026-3699 | 0.6.0 | frozen Phase 4 compatibility baseline | PHASE_5_FRAMEWORK_UPGRADE |
| twisted | 23.10.0 | TRANSITIVE | YES | HIGH | PYSEC-2026-160 | 26.4.0 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| twisted | 23.10.0 | TRANSITIVE | YES | HIGH | PYSEC-2026-160 | 26.4.0rc2 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |
| twisted | 23.10.0 | TRANSITIVE | YES | HIGH | PYSEC-2026-1992 | 24.7.0rc1 | frozen Phase 4 compatibility baseline | CHANNELS_MODERNIZATION |

## Release disposition

`REMAINING_CRITICAL_HIGH_MAPPED = YES`

Cleanup reduced unused attack surface but did not make the system production
ready. Django fixes belong to the Phase 5 framework upgrade; general crypto
transitives to the dependency upgrade; Channels/Twisted/TLS findings to Channels
modernization; and Pillow/PDF-chain findings to PDF modernization. Any reachable
critical/high finding remains a production blocker until fixed or explicitly
accepted by the authorized security owner.
