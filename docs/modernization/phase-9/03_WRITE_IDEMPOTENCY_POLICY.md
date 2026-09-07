# Phase 9 write idempotency and concurrency policy

| Operation | Current semantics | Automatic retry safe | Duplicate risk | Concurrent request risk | Current DB protection | Idempotency key required | Lost-update protection required | Frontend migration ready |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `PATIENT_CREATE` | authorized company + identification lookup, then reuse/create | conditionally yes after a completed request; frontend retry remains disabled | low sequential, possible concurrent duplicate | lookup/create race | atomic transaction, no proven unique company+identification constraint | not for current UI; reconsider with DB uniqueness | no | **YES**, current React slice retained |
| `PATIENT_UPDATE` | atomic last-write-wins field replacement | no for concurrent edits | none | high lost-update risk | transaction only | no; a key does not solve stale edits | **YES** | **NO** |
| `EXAM_CREATE` | reuse same patient/type/company/date or create | sequential retry tends to reuse | possible under concurrent lookup/create | duplicate same-day exam | atomic transaction, no matching unique constraint | **YES before migration**, paired with DB invariant | no for immutable create input | **NO** |
| `SAMPLE_MUTATION` | authorized sample selection/diagnostic and exam report fields set atomically | repeated identical payload is value-idempotent | no new sample for state mutation | last writer can overwrite clinical state | atomic transaction and tenant/coherence checks | not primary control | **YES** for future editing UI | **NO for new migration** |
| `CAPTURE` | decode/write numbered JPEG, then create sample | no | high on timeout/retry | count+1 filename/sample race | atomic DB service plus local file compensation, no cross-worker file lock | **YES** | concurrency reservation/uniqueness also required | **NO** |
| `REPORT_GENERATION` | render and overwrite deterministic PDF, then update exam URL | no guarantee; repeat is expensive and content may differ | duplicate work/response | competing generation can overwrite output | atomic DB service plus same-process file restore | **YES** or a unique generation job/request token | generation lock/version required | **NO** |

Patient Create keeps its current get-or-reuse contract and frontend automatic
retry remains `false`. Before expanding concurrency, add an approved database
uniqueness invariant or a lock around company+identification; do not infer
global identity ownership across tenants.

Patient Update remains blocked. The recommended future contract is an explicit
integer version (or reliable `updated_at`) exposed as an ETag. The API requires
`If-Match`, performs a conditional update on tenant + patient + version,
increments the version atomically and returns `412 Precondition Failed` for a
stale representation. Tests must cover two editors and disclosure-safe errors.

Exam Create should add a reviewed uniqueness/locking rule for the exact product
meaning of a same-day exam and a request-scoped idempotency record. Capture must
reserve a unique capture identity before file creation. Report generation must
serialize/version generation and replay a completed response for the same key.
No generic speculative `Idempotency-Key` subsystem is introduced in Phase 9.

`FUTURE_MUTATION_GATE = PASS`: Exam Create, Capture, Report Generation and
Patient Update remain explicitly blocked until their row above is changed by a
reviewed implementation plus concurrency/replay tests.
