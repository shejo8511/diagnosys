# Phase 9 checkpoint manifest

The repository began with 107 dirty porcelain entries and no staged paths. This
manifest separates Phase 9 work from prior user/modernization provenance. It is
not a staging or commit instruction.

## Phase 9 artifacts

| Classification | Paths | Purpose |
| --- | --- | --- |
| `AUDIT_INFRASTRUCTURE` | `security_audit/catalog.py`, `context.py`, `models.py`, `services.py`, `middleware.py`, app initializers | controlled privacy-minimal append-only events and request context |
| `AUDIT_INTEGRATION` | `company/services.py`, `patient/services.py`, `exam/services/{exams,samples,capture,reports}.py`, `user/{views.py,api/views.py}`, `exam/api/views.py` | auth, password, patient, exam, sample, capture, report and protected-read evidence |
| `RATE_LIMIT_INFRASTRUCTURE` | `security_audit/rate_limits.py`, `models.py`, `catalog.py`, `management/commands/cleanup_rate_limits.py` | PostgreSQL atomic buckets, HMAC identities, cleanup |
| `RATE_LIMIT_INTEGRATION` | `user/{views.py,api/views.py}`, `company/views.py`, `patient/api/views.py`, `exam/{views.py,api/views.py}` | API/legacy high-risk endpoint controls |
| `REQUEST_ID` | `security_audit/context.py`, `middleware.py`, settings registration | canonical server UUID/header/audit correlation |
| `PRODUCTION_SETTINGS` | `.env.example`, `exam_core/settings.py`, `settings_test.py`, `settings_production.py` | policies, explicit hosts/origins, independent HMAC key, proxy trust |
| `DEPLOY_PROXY` | `deploy/nginx/diagnosys.conf.template` | HTTPS same-origin React/API/WS/legacy/static reference with `/media/` denial |
| `CSP` | Nginx template and production policy constant | strict route-scoped React CSP and header ownership |
| `MIGRATION` | `security_audit/migrations/0001_initial.py` | two new tables, constraints and append-only PostgreSQL trigger |
| `SECURITY_TEST` | `tests/audit/`, `tests/rate_limit/`, `tests/deployment/`, production settings and architecture test updates | 35 new tests over the 244 baseline |
| `SCRIPT` | `scripts/preproduction_gate.sh`; small synthetic-env extension to existing `scripts/security_gate.sh` | reproducible broad automated gate while keeping the historical gate usable |
| `DOCS` | `docs/modernization/phase-9/00` through `14` | architecture, policy, runbooks, evidence and handoff |

## Mixed provenance

`company/services.py`, `patient/services.py`, the exam service layer, API apps,
production/test settings, security tests and historical gate were untracked or
already part of the dirty modernization worktree before Phase 9. Phase 9 added
security integrations in place without resetting, cleaning or claiming the
earlier content. Tracked legacy adapters/settings were also already modified;
their unrelated user changes were preserved.

The nine company/exam/patient historical migrations are prior Phase 1C work,
not Phase 9 migrations. They remain byte-identical and are classified as
`MIXED_PROVENANCE / PROTECTED`, never as newly generated Phase 9 files.

## Manual and excluded material

| Classification | Material/action |
| --- | --- |
| `MANUAL_PRODUCTION_ACTION` | external rotation/revocation, TLS issuance, real domain config, proxy/firewall deployment, history rewrite coordination, HSTS decision, retention/legal decision, capture-size policy |
| `DO_NOT_VERSION` | real `.env`, passwords/tokens, certificate/private keys, secret replacement maps, external backup mirrors, database dumps, test databases, `.DS_Store`, `db.sqlite3`, real clinical media, generated PDFs/images, venvs/node_modules/build caches |

No runtime dependency, Redis, Celery, real certificate or frontend business
slice was added. Python and npm lock hashes are unchanged. No `git add`, commit,
merge, rebase, BFG/filter-repo, force push, SQLite mutation, production database
mutation or real-media write was performed.
