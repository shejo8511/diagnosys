# Phase 6 remaining architectural debt

| Classification | Remaining item | Risk / reason retained | Recommended future phase |
| --- | --- | --- | --- |
| `VIEWS_STILL_COMPLEX` | membership/country/province/city catalog CRUD views mix form, query and response concerns | these are simple legacy single-model operations, not the highest-value reusable clinical writes | API work or a focused catalog cleanup after contracts exist |
| `VIEWS_STILL_COMPLEX` | `user.views.register` still contains verbose dual-form/presentation branching | input/presentation behavior is characterized; the multi-model write is now extracted | Phase 7 serializer/use-case adapter design |
| `VIEWS_STILL_COMPLEX` | inactive/unreachable legacy PDF blocks and unused consultation helpers remain in patient/exam views | deleting or rewriting whole mixed-provenance files would violate the incremental/no-big-bang constraint | dedicated dead-code removal with characterization evidence |
| `HTTP_COUPLED` | sign-in/out, messages, pagination, HTML rendering, JSON projection and file delivery | these are correctly adapter concerns, not missing application services | retain; add parallel API adapters where needed |
| `HTTP_COUPLED` | legacy `saveExams`, `guardar_select_diagnostic`, `download_pdf`, `record_diagnostic` routes/helpers are not part of the extracted active workflow | some are disabled/unrouted or reflect obsolete model fields/path assumptions | explicitly retire or redesign after route/consumer inventory |
| `CROSS_DOMAIN_COUPLING` | Exam-owned `PatientExam`/`ExamSample` remain physically in `patient.models` | app-label/table/migration stability takes precedence in Phase 6 | keep documented; only reconsider in a separately planned data migration, if ever justified |
| `CROSS_DOMAIN_COUPLING` | `user` HTML adapter composes Company and exam catalog data; `company.forms` has a historical exam import | adapter composition is acceptable; unused import cleanup is low priority | opportunistic cleanup with tests |
| `CROSS_DOMAIN_COUPLING` | compatibility functions in `patient.views` and `exam.views` preserve Python-level callers | business implementation is delegated, but import ownership remains legacy | deprecate after all callers adopt services |
| `LEGACY_WEB_SOCKET` | username-named groups and current message shape remain | secure tests pass; Phase 6 explicitly forbids a Channels redesign or Redis | version protocol only when a real client requirement exists |
| `LEGACY_PDF` | xhtml2pdf template/path/naming and compatibility response header behavior remain | observable output must not change in architectural extraction | improve/report storage in a later, separately characterized phase |
| `LEGACY_FRONTEND` | server templates and capture JavaScript remain legacy | no frontend/API modernization is authorized in Phase 6 | after `/api/v1` contracts stabilize |
| `OTHER` | Membership/location catalog scope remains global under existing behavior | inventing tenant ownership would be a business/security policy change | product decision plus explicit authorization tests |
| `OTHER` | local filesystem writes cannot be transactionally committed with PostgreSQL | small compensating cleanup exists for capture/report, but not a distributed transaction | revisit storage only when a concrete deployment requirement exists |
| `OTHER` | no general rate limiting, audit trail, CSP deployment policy or production TLS proxy is configured here | these remain pre-production concerns outside modular extraction | production-hardening/deployment phase |

No `shared` dumping ground, repository layer, message bus, Celery, Redis, new
frontend, or speculative storage abstraction was added to hide this debt.

`REMAINING_ARCHITECTURAL_DEBT_STATUS = DOCUMENTED`
