# Phase 8 frontend architecture

## Ownership and dependency direction

| Folder | Ownership |
| --- | --- |
| `src/api/` | central HTTP/error/CSRF transport only |
| `src/app/` | one QueryClient, providers, router, shell, error boundaries |
| `src/features/session/` | current-user contract, query, guard, context |
| `src/features/company/` | current-Company contract, query, guard, context |
| `src/features/patients/` | Patient contract/API/hooks/list/detail |
| `src/shared/config/` | base path and safe legacy links |
| `src/shared/observability/` | privacy-safe future reporter boundary |
| `src/styles/` | lightweight CSS tokens/layout/components |
| `src/test/` | synthetic fixtures, render helpers, static boundary tests |

```mermaid
flowchart TD
    Browser[Browser at /app/] --> Router[React Router basename /app]
    Router --> Session[SessionGate / current user]
    Session --> Company[CompanyGate / current Company]
    Company --> Shell[Authenticated application shell]
    Shell --> Patients[Patient list and detail pages]
    Patients --> PatientHooks[Explicit Patient query hooks]
    Session --> SessionHooks[Session query hook]
    Company --> CompanyHooks[Company query hook]
    PatientHooks --> PatientAPI[Feature Patient API module]
    SessionHooks --> SessionAPI[Feature Session API module]
    CompanyHooks --> CompanyAPI[Feature Company API module]
    PatientAPI --> Client[Central typed fetch client]
    SessionAPI --> Client
    CompanyAPI --> Client
    Client --> Proxy[Vite or production same-origin proxy]
    Proxy --> API[Django /api/v1]
    API --> Policy[Backend selectors, services, tenant policy]
```

Components never call raw `fetch`, know a backend host, import a Django
concept, or perform tenant authorization. Feature API functions depend on the
central client; hooks depend on feature API; pages depend on hooks. API modules
do not import React components. Static Vitest rules enforce these boundaries.

TanStack Query owns remote state only. Stable keys are `session/current`,
`company/current`, `patients/list/{filters}`, and
`patients/detail/{patientId}`. There is no generalized `useApiEverything`,
client-state library, or cache persistence.

Routing exposes `/app/`, `/app/patients`, and
`/app/patients/:patientId`. A top-level render boundary and route error page
sanitize unexpected failures. Semantic tables, headings, lists, links,
buttons, focus styles, skip navigation, live loading text, and responsive CSS
establish the accessibility baseline.

Tests use Vitest/jsdom, Testing Library, user-event, native fetch stubs, and
synthetic values. No production clinical record is embedded in fixtures.

`FRONTEND_ARCHITECTURE_STATUS = PASS`
