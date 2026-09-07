# Session cache isolation

All session boundaries clear the **entire** QueryCache and MutationCache,
including current user, company, patient list/detail, exam list/detail and binary
Blob queries. Limiting cleanup to identity keys would leave clinical data.

On confirmed logout, expired protected request or bootstrap, the lifecycle
version increases and the rendering boundary becomes inactive. In-flight reads
are canceled and caches cleared. SessionGate unmounts the whole clinical subtree.
SampleImageViewer and ExamReportViewer also observe the boundary themselves,
so standalone consumers cannot immediately refetch from their still-mounted
observer or retain their image/PDF.

Blob owner effects call URL.revokeObjectURL on unmount/change. Only the existing
Blob effects own revocation; no competing global Blob registry is introduced.
Queries cannot restore canceled previous-session results.

MutationCache clearing alone does not stop an in-flight server write. Therefore
global onMutate captures the session version and rejects inactive boundaries;
global onSuccess rejects a stale version **before** feature success callbacks
can seed patient data or navigate. Errors from older mutations cannot expire a
newer user's session. A second version check in global onSettled prevents
mutateAsync from resolving if logout occurred during a feature's awaited cache
invalidation, so the form cannot then navigate using the old response.
Existing clinical mutations have retry=false and
networkMode=always, preventing an offline mutation queue from auto-replaying on
reconnect. This cannot undo a write already accepted by Django and does not
claim to solve backend idempotency/concurrency.

Login checks are direct API calls, not cached queries or mutation variables.
Only fresh user and company results for the current, unaborted version are
seeded together. User A → logout → user B has an integration test with a distinct
identity; stale patient/exam caches, late reads, late mutations and re-armed
one-shot expiry have targeted tests.

Scope: this is the lifecycle of the mounted React application. An idle separate
tab learns about server logout on its next protected request; no cross-tab
broadcast, periodic polling or guaranteed JavaScript heap zeroization is claimed.
