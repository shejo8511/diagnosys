# Phase 9 pre-change baseline

Captured on 2026-08-30 before any Phase 9 application, migration, deployment,
test, script or documentation change.

## Repository identity and provenance

| Field | Value |
| --- | --- |
| Branch / HEAD | `main` / `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Default porcelain entries | 107 |
| Modified / deleted / untracked | 53 / 19 / 35 |
| Staged paths | 0 |
| Tracked diff | 72 files, 772 insertions, 2108 deletions |

The dirty worktree contains user work and completed uncommitted modernization
through Phase 8E. Phase 9 may add only the authorized security infrastructure,
integrations, migrations, tests, deployment template, scripts and
`docs/modernization/phase-9/`. No unrelated path may be reset, restored,
cleaned, staged, committed, merged, rebased or rewritten.

## Required contract review

The Phase 3D secret-history, rate-limit, audit and production configuration
plans; Phase 6 transaction/business rules; Phase 7 API/authentication/catalog;
Phase 8 frontend security/architecture; and Phase 8D/8E clinical media,
privacy, CSP and audit requirements were read before implementation.

They require PostgreSQL-only durable controls, SessionAuthentication plus
CSRF, tenant-aware services/selectors, privacy-minimal technical identifiers,
same-origin production topology, authorized clinical media delivery and no
automatic external rotation or Git history rewrite.

## Verified pre-change gates

| Gate | Result |
| --- | --- |
| Python / Django | 3.13.15 / 5.2.17 |
| `manage.py check` / migration drift | PASS / none |
| backend independent suite | 244 PASS in 763.33 s |
| security gate | PASS: 52 + 88 + 13 + 244 |
| known security failures / XFAIL | 0 / 0 |
| `pip check` | PASS |
| isolated `pip-audit 2.10.1` | 0 known vulnerabilities |
| Node / npm | 24.20.0 / 11.19.0 |
| frontend typecheck / lint | PASS / PASS |
| frontend tests | 90 PASS |
| frontend build | PASS, 157 modules |
| npm audit Critical / High / total | 0 / 0 / 0 |

The isolated test database was `test_diagnosys_phase2` at
`localhost:5434`; it was removed after each lifecycle. Test settings rebase
all media/report writes to a process-owned temporary directory. The expected
dry-run warning for the absent disposable database does not affect the
successful no-drift result.

## Pre-change fingerprints

| Artifact | SHA-256 / count |
| --- | --- |
| PostgreSQL production data | `a8917b9c5a370802eddc4fc13c802fc8b44fda77eadfefccceb0c2e25077d168` |
| PostgreSQL production schema | `63fd64a940bb75d3f842cda65a82829f4a12a582b262e008d9dc02928ab3c5ba` |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| real media | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` / 487 |
| Python exact lock | `894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29` |
| frontend package | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` |
| frontend lock | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` |
| protected historical migrations | 9/9 present and matching |

Zero `test_diagnosys*` databases remained after Gate 1. The exact source
fingerprints for production settings, API exception handling, current legacy
and API adapters, write services, Vite configuration and the original security
gate were also captured in the task evidence before edits.

`GATE_0_STATUS = PASS`
