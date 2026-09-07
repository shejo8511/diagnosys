# Phase 3D rate-limiting plan

No limiter was added during stabilization because there is no reviewed shared
counter backend, deployment topology or user/tenant quota policy. A per-process
memory limiter would be inconsistent across workers and could create unsafe
availability behavior.

## Priority surfaces

| Surface | Risk | Current protection | Rate limit recommended | Implementation phase |
| --- | --- | --- | --- | --- |
| `POST /user/signin/` | Credential guessing and account enumeration | CSRF-protected Django authentication with uniformity still requiring review; no limiter | Yes: progressive delay and bounded account/network attempts with uniform response | Pre-production security control after centralized-counter design |
| `POST /user/api/login/` | Token brute force / automated abuse | Authentication response; no limiter | Yes: distinct API bucket, standard 429 and `Retry-After` | Pre-production security control after centralized-counter design |
| `POST /user/register/` | Account/resource creation abuse | Existing authentication/CSRF/authorization behavior; no limiter | Yes: low sustained actor/tenant/network rate plus a separate burst budget | Post-stabilization privileged-operation hardening |
| `POST /company/user/<id>/change_password/` | Credential takeover / administrator abuse | Authenticated, tenant-aware, POST+CSRF; no limiter | Yes: very low actor/tenant/target-account rate and reauthentication review | Post-stabilization credential-management hardening |
| `POST /exam/guardar-captura/` | CPU, memory, filesystem and clinical-storage exhaustion | Authenticated, tenant-authorized and CSRF-protected; no quota/limiter | Yes: request-size ceiling, user/tenant/exam burst budget and safe retries | Post-stabilization clinical-ingest hardening before scale-out |
| Report/PDF and protected media endpoints | Expensive rendering or bulk clinical-data access | Authenticated and resource/tenant authorized; no limiter | Yes: separate render/download budgets while preserving legitimate clinical access | Post-stabilization availability hardening |

## Design requirements

- Use a centralized, highly available counter store with explicit timeout and
  fail-open/fail-closed decisions per endpoint; do not infer identity solely
  from untrusted forwarding headers.
- Apply tenant and authenticated-user dimensions so one shared address cannot
  unfairly block an entire clinic.
- Return deterministic 429 responses without disclosing whether an account,
  patient or exam exists.
- Exclude passwords, tokens, clinical content, patient identifiers and raw IP
  addresses from limiter logs; use short-lived keyed surrogates where needed.
- Provide operational dashboards and alert thresholds without high-cardinality
  clinical labels.
- Validate limits with realistic capture/report traffic and rollback controls
  before enforcement.

Rate limiting is recommended before internet-facing production, especially for
authentication and capture endpoints, but implementation belongs to a scoped
post-stabilization change with its own tests.
