# Phase 6 domain boundaries

## Ownership decision

Ownership below is conceptual application-domain ownership. Physical Django
model locations, app labels, migrations, table names, and relations remain
unchanged.

| Domain | Responsibility | Models owned |
| --- | --- | --- |
| Identity / access | authentication, sessions, credentials, actor identity, password changes | Django `auth.User` (used through the existing `user` app; no duplicate user model) |
| Organization / company | tenant account, plan, locations, tenant-management authorization | `Membership`, `Country`, `Province`, `City`, `Company` |
| Patient | patient demographic record and tenant-bound patient lookup | `Patient` |
| Exam / capture / reporting | exam-type catalog, clinical exam instance, sample capture/selection, diagnostics and report generation | `TypeExam`; conceptually `PatientExam` and `ExamSample`, which remain physically in `patient.models` |

Every model has one owner. The physical placement exception for `PatientExam`
and `ExamSample` is deliberate: moving them would change Django model metadata,
app labels, table identity, and migration history, which Phase 6 forbids.

## Identity / access

| Field | Current boundary |
| --- | --- |
| Responsibility | sign-in/out, Django user creation, session authentication, password hashing/change |
| Business rules | passwords use Django hashing; ordinary actors may change only themselves; superusers may manage any user; staff alone gains no cross-tenant privilege |
| Authorization | `users_manageable_by(actor)` currently lives in `company.authorization` because account management is attached to tenant administration |
| Read use cases | current user/session, managed-user lookup |
| Write use cases | sign-in/out, company-account registration, managed password change |
| External dependencies | Django auth/session/forms |
| Dependencies on domains | registration orchestrates Organization creation; otherwise foundational |
| Current cross-domain imports | `user.views` imports Company/location/membership models and `TypeExam` for home/registration adapters |
| Proposed boundary | keep HTTP/session behavior in `user.views`; place reusable registration/password writes in Company services while retaining Django auth as identity owner |

## Organization / company

| Field | Current boundary |
| --- | --- |
| Responsibility | tenant record, membership plan, locations, company-owned user administration |
| Business rules | `Company.user` is one-to-one; ordinary actor manages only its own company/user; superuser has platform scope; location uniqueness is constrained by model metadata |
| Authorization | `company.authorization.companies_manageable_by` and `users_manageable_by` |
| Read use cases | own/manageable company, administrative company list, location options |
| Write use cases | company-account registration, company + linked-user edit, password management, catalog CRUD |
| External dependencies | Django auth User, uploaded company logo, filesystem user media root |
| Dependencies on domains | Identity for user ownership/audit fields; no clinical-domain dependency is required by core models |
| Current cross-domain imports | forms contain an unused `exam.TypeExam` import; views import user forms |
| Proposed boundary | selectors centralize authorized company/user reads; services own multi-model registration/edit and password changes; trivial single-model catalog form saves may remain views |

## Patient

| Field | Current boundary |
| --- | --- |
| Responsibility | tenant-bound patient demographics and patient discovery |
| Business rules | existing patient is reused by `(company, identification)`; age is calculated from birthday; company comes from authenticated actor in adapters |
| Authorization | `patient.authorization.patients_accessible_by` |
| Read use cases | patient by identification, patient/exam listing adapter |
| Write use cases | get-or-create patient |
| External dependencies | PostgreSQL/Django ORM |
| Dependencies on domains | Organization for tenant ownership; Identity for audit actors |
| Current cross-domain imports | `patient.models` imports Company and TypeExam because the same historical app also stores exam models |
| Proposed boundary | patient selector and HTTP-free patient service; no schema or uniqueness change |

## Exam / capture / reporting

| Field | Current boundary |
| --- | --- |
| Responsibility | exam catalog, same-day exam creation/reuse, sample persistence/selection, diagnostics, image capture, PDF generation/delivery, WebSocket transport |
| Business rules | same patient/type/company/day reuses an exam; sample graph must agree with exam/patient/type/company; capture authorizes and validates nested identifiers before decode; report includes selected samples; delivery is separately authorized |
| Authorization | `exams_accessible_by` and `samples_accessible_by`; company policy protects WebSocket room ownership |
| Read use cases | scoped exam list/detail, scoped samples, report input graph |
| Write use cases | start/reuse exam, capture sample, update sample selection/diagnostics, update exam narrative, generate/persist PDF |
| External dependencies | Pillow, filesystem, Django templates, xhtml2pdf, Channels/Daphne |
| Dependencies on domains | Patient, Organization, Identity, and the TypeExam catalog |
| Current cross-domain imports | `exam.views` imports Company, patient models/policies, and write helpers from `patient.views` |
| Proposed boundary | `exam.selectors`; focused exam/sample/capture/report services; views and consumer remain transport adapters; report HTTP response/delivery stays outside services |

## Allowed dependency graph

Arrows point from a consumer to a dependency.

```mermaid
flowchart TD
    ORG[Organization / Company] --> ID[Identity / Access]
    PAT[Patient] --> ORG
    PAT --> ID
    CAT[Exam Type Catalog] --> ID
    CLIN[Exam / Capture / Reporting] --> PAT
    CLIN --> ORG
    CLIN --> CAT
    CLIN --> ID
    HTTP[HTTP Adapters] --> ORG
    HTTP --> PAT
    HTTP --> CLIN
    WS[WebSocket Adapter] --> ORG
```

## Current exceptions and constraints

- `patient.models` physically hosts two Exam-owned models and imports
  `exam.TypeExam`; this is a migration-preservation exception, not permission
  to move models.
- `exam` adapters necessarily import the historical `patient.models` classes;
  new services must not introduce a service-to-service cycle.
- the `user` HTTP adapter composes identity, company, and exam-catalog data;
  cross-domain composition is allowed at adapter/application boundaries.
- Membership and location catalogs are currently global rather than tenant
  owned. Phase 6 preserves that behavior and does not invent a new rule.
- no `shared` package is justified yet; small domain-local helpers remain with
  their owners.

`DOMAIN_BOUNDARY_STATUS = PASS`
