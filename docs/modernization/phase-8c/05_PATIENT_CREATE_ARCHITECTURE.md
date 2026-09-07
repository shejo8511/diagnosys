# Phase 8C Patient Create architecture

```mermaid
flowchart TD
    Route[/app/patients/new/] --> Gates[SessionGate + CompanyGate]
    Gates --> Form[PatientCreatePage in-memory form]
    Form --> Validation[Required/basic presentation validation]
    Validation --> Mutation[useCreatePatient retry=false]
    Mutation --> CSRF[GET /api/v1/auth/csrf/]
    CSRF --> Client[central apiRequest + same-origin cookie]
    Client --> Post[POST /api/v1/patients/ + X-CSRFToken]
    Post --> Serializer[PatientCreateSerializer]
    Serializer --> Service[get_or_create_patient]
    Service --> Policy[authenticated Company authorization]
    Policy --> PostgreSQL[(PostgreSQL)]
    PostgreSQL --> Confirmed[Patient response: 201 new / 200 reused]
    Confirmed --> DetailCache[seed patients/detail/id]
    Confirmed --> ListCache[invalidate patients/list only]
    DetailCache --> Navigate[/app/patients/id/]
```

## Responsibilities

| Layer | Responsibility |
| --- | --- |
| route/page | semantic form, current Company information, in-memory values, accessible errors/pending/cancel |
| `PatientCreateInput` | only identification, full name and ISO birthday input |
| `createPatient` | ephemeral CSRF bootstrap plus central-client JSON POST |
| `useCreatePatient` | mutation with explicit `retry: false`, confirmed detail seed and targeted list invalidation |
| QueryClient | one global session-expiry handler shared by queries and mutations |
| backend | field/business validation, duplicate semantics, tenant/Company/ownership and persistence |

## Write-state behavior

A synchronous ref plus TanStack `isPending` prevents a second local mutation
from double click, repeated submit, or Enter+click. Inputs, submit and Cancel
navigation are disabled while the request is pending. There is no optimistic
Patient and no mutation replay.

On success the server representation is written to the matching Patient detail
key, only the `patients/list` prefix is invalidated, and navigation uses the
server-returned numeric ID. Session, Company, Exam and unrelated caches are not
cleared.

Client validation covers required/blank values, serializer maximum lengths,
and the legacy future-date presentation guard. DRF/service policy remains the
authority. Only allowlisted `validation_error.details` fields are rendered;
every other error uses sanitized local text. React escaping is the only output
path.

`PATIENT_CREATE_ARCHITECTURE_STATUS = PASS`
