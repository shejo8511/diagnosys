# ADR-006 — Background processing

## STATUS

Proposed; no queue changes in audit.

## CONTEXT

Celery code contains only unreferenced `debug_task`; no package, broker, result backend, schedule or business tasks. Redis is absent. Capture and PDF are synchronous; durations are not measured.

## PROBLEM

Decide whether Celery/Redis are needed and keep a safe path for future long work.

## ALTERNATIVES

1. Keep Celery + add Redis/RabbitMQ.
2. Replace with RQ/Dramatiq.
3. Django Tasks.
4. Synchronous services/management commands now; queue later if measured.
5. Cloud-native scheduled/jobs.

## DECISION

Classify Celery as **NOT CURRENTLY USED** and Redis as **NOT USED**. Use idempotent synchronous services now; scheduled maintenance via management command/job. Add a durable queue/worker only when metrics/SLO/retries require it.

## RATIONALE

There is no task workload to justify operations. Django 6 Tasks still needs an external production worker/backend and target Django is 5.2 LTS. A clean service contract preserves future options.

## CONSEQUENCES

- PDF/capture remain synchronous initially and must be measured/limited.
- Celery scaffold can be removed only after external-consumer characterization.
- No Redis infrastructure cost.

## RISKS

PDF latency may grow; retrying non-idempotent work may duplicate files; removing legacy integration without usage evidence.

## MIGRATION_IMPACT

No immediate implementation. Instrument first. If background is later selected, enqueue IDs after commit, use idempotency/retry states and create a new ADR for backend/broker.
