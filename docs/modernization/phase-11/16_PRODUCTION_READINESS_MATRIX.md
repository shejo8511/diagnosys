# Production readiness matrix

2026-09-05. Reference code/config readiness and actual deployment are separate.
PASS below describes completed local engineering where stated. OPEN describes
external reality; writing a runbook is not evidence of execution. Final full
gate evidence is recorded in the checkpoint manifest, not inferred from Phase 11A.

| CONTROL | CODE_COMPLETE | CONFIG_COMPLETE | AUTOMATED_TEST | MANUAL_ACTION | EVIDENCE | BLOCKER |
| --- | --- | --- | --- | --- | --- | --- |
| Resumed Gate 1 after repair | PASS | PASS | PASS: 305 backend / 146 frontend | NOT_APPLICABLE | 00B new independent baseline | No |
| Env inventory / fail-closed policy | PASS | PARTIAL: reference PASS; real values OPEN | PASS: setting positives/negatives | OPEN: inject approved real values | 01, settings tests, .env.example | Production values |
| Production server initialization | PASS | PASS reference | PASS: independent WSGI/ASGI, Gunicorn config, launcher rejection | OPEN: supervisor/service account | 03, operational tests | Real supervision/network |
| React build and `/app/` routing | PASS | PASS reference | PASS: build, seven actual refresh paths, MIME/cache/CSP | OPEN: publish approved artifact | 02, proxy smoke | Deployment |
| Ignored artifacts | PASS | PASS | PASS: Git ignore checks | OPEN: release staging review | 02, checkpoint | Dirty worktree review |
| Django and legacy static | PASS | PASS | PASS: disposable collectstatic + Nginx probe | OPEN: real collectstatic/permissions | 02, operational test | Deployment |
| API/legacy/WebSocket proxy | PASS | PASS reference | PASS: local Nginx / synthetic 200/403/101 | OPEN: actual service/browser acceptance | 03, proxy fixture, existing Channels tests | Real WS acceptance |
| Private media denial | PASS | PASS reference | PASS: direct denial and tenant regression | OPEN: private persistent mount | 02, 03 | Storage proof |
| Forwarded header trust | PASS | PASS reference | PASS: invalid config and spoof overwrite tests | OPEN: verify firewall then acknowledge | 01, 03 | External port proof |
| Real TLS/domain | PASS runbook | OPEN | PARTIAL: renderer / HTTP-adapted routing only | OPEN: DNS, chain, key, renewal, verified HTTPS | 04 | YES; real TLS not tested locally |
| HSTS current policy | PASS | PASS current values | PASS: exact headers/settings; W005/W021 explicit | OPEN: signed keep/change decision | 05 | Owner decision |
| Audit retention | PASS decision package | OPEN final policy | PARTIAL: audit regression; no legal-duration validation | OPEN: Legal/Product policy | 06 | Owner/legal decision |
| Rate-limit semantics / Phase 11A preservation | PASS unchanged | PASS unchanged defaults | PASS: original suite, strict security, hashes | NOT_APPLICABLE: no policy change | 00B, limiter/test fingerprints | No local gap |
| Capture bounded size | PASS | PARTIAL: interim PASS, final value OPEN | PASS: sizes and actual 2621440/2621441 boundaries | OPEN: camera/quality/load approval | 07 | Product decision |
| Secrets/revocation | PASS inventory/runbook | OPEN external state | PARTIAL: placeholder/input checks; no external revocation proof | OPEN: rotate/revoke consumers | 08 | YES |
| Git history | PASS precheck/runbook | OPEN remediation | PARTIAL: metadata checks only | OPEN: coordinated owner/team operation | 09 | YES |
| SQLite legacy disposition | PASS documentation | OPEN reconciliation | PASS: no active SQLite use; archive hash preserved | OPEN: group/media/business decisions | 10 | Removal blocked, PG-only cutover unaffected |
| Health/readiness | PASS | PASS reference | PASS: methods/no-store, query count, redacted failure, public denial | OPEN: actual monitoring wiring | 03, health tests | Operations |
| Privacy-safe logging | PASS | PASS reference | PASS: four failures, formatter, real proxy allowlist | OPEN: retention/access/alerts approval | 11 | Operations signoff |
| Backup and media restore | PASS runbook | OPEN real policy/evidence | OPEN: real restore drill; fresh migration is not its substitute | OPEN: encrypted backup/media pair and restore drill | 12 | YES |
| Cutover and rollback | PASS runbooks | OPEN authorization | PARTIAL: read-only smoke on local fixture | OPEN: owner-controlled execution/acceptance | 13, 14 | YES |
| Reproducible dependencies | PASS unchanged locks | PASS local | PASS: fresh venv/npm ci, checks/build/146 tests/audits | OPEN: release artifact provenance | Checkpoint | Release approval |
| PostgreSQL migrations | PASS | PASS local | PASS: fresh migrate includes audit; no drift; protected hashes | OPEN: actual target plan review | Gate V2 | Real target review |
| Regression / security gate | PASS | PASS local harness | PASS: 388 backend / 146 frontend; gate V2 | NOT_APPLICABLE locally | Checkpoint | No deployment inference |
| Existing React and legacy parity | PASS unchanged business slices | PASS | PASS: full suites + characterization/security | OPEN: actual acceptance | 13, checkpoint | Clinical concurrency still separate |

The nine original migrations, audit model/migration, limiter algorithm and
Phase 11A clock tests remain unchanged. No new clinical concurrency issue was
identified or addressed; known concurrency/design work is not completed by
this operational phase. No new React business slice, Redis, Celery, database
engine or dependency upgrade was introduced.

PHASE_11_STATUS=PASS. CODE_CONFIGURATION_READY=YES. AUTOMATED_VALIDATION=PASS.
Gate V2 completed with exit 0; see 17_CHECKPOINT_MANIFEST.md for exact results
and unchanged data/source fingerprints. PARTIAL/OPEN rows above represent real
external rollout state, not unfinished locally automatable engineering.
MANUAL_EXTERNAL_ACTIONS_COMPLETE=NO. READY_FOR_PRODUCTION=NO.
Manual owners/evidence are in 15_MANUAL_PRODUCTION_CHECKLIST.md.
