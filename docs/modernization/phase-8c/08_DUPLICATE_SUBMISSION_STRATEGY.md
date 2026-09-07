# Phase 8C duplicate-submission strategy

## Local protection

The form checks a synchronous `submissionInFlight` ref before invoking the
mutation and also respects TanStack `isPending`. During the request it disables
inputs and submit, changes the label to “Guardando…”, exposes a live status,
and prevents Cancel navigation. A rapid-double-submit test fires two submit
events in the same turn and observes exactly one CSRF bootstrap and one POST.

Mutation retry is explicitly `false` in both the hook and the QueryClient
default. No failure path replays the POST automatically.

## Server semantics and limitations

The existing service performs Company-scoped get-or-create:

- new identification → one Patient and HTTP 201;
- existing identification in the authorized Company → original Patient and
  HTTP 200; submitted replacement demographics are ignored.

Backend API/service tests prove sequential reuse and foreign-Company denial.
The frontend preserves this behavior and always navigates to the returned ID.

This is not a claim of globally distributed idempotency. The current service
uses lookup-then-create and Phase 8C adds no idempotency key or database
constraint. Concurrency hardening and audit remain pre-production work. After
an ambiguous network result, the UI directs the user to inspect the Patient
list before manually trying again.

`DOUBLE_SUBMIT_PROTECTED = YES_LOCAL_PENDING_WINDOW`

`BACKEND_DUPLICATE_SEMANTICS = GET_OR_CREATE`

`DISTRIBUTED_IDEMPOTENCY = NOT_CLAIMED`
