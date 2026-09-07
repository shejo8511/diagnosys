# ADR-005 — Application architecture

## STATUS

Proposed by audit.

## CONTEXT

Apps are named after entities but views cross-import and contain business, ORM, storage, PDF and HTTP. No team/load/regulatory evidence justifies distributed services.

## PROBLEM

Allow substantial feature/role/rule growth without a disorderly monolith or premature distributed complexity.

## ALTERNATIVES

1. Continue layered/technical monolith unchanged.
2. Modular monolith by bounded context.
3. Microservices now.
4. Full new application.

## DECISION

Adopt a **modular monolith** with Accounts, Organizations, Locations, Patients and Examinations; shared infrastructure only for audit, observability and storage ports.

## RATIONALE

Local transactions and one deploy match the size/team evidence. Domain ownership prevents permission/rule leakage. Modules create future extraction seams without network/distributed data today.

## CONSEQUENCES

- Imports/contracts and ownership become review gates.
- Existing app paths may remain temporarily; physical moves follow tests.
- No generic global `services/` directory.

## RISKS

Nominal modules without enforcement; shared becoming dumping ground; cross-domain model imports persisting.

## MIGRATION_IMPACT

Incremental strangler by use case. Microservice extraction requires a later ADR with independent scale/runtime/team/regulatory evidence.
