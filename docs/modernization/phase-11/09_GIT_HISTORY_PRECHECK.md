# Git history remediation precheck

2026-09-05, read-only metadata checks. Repository root is `exam_core`, not its
parent workspace. HEAD `c45f19188b3b990dd2fb39a9387204199d6cf261`, branch `main`.
Remote: `origin`, HTTPS `github.com/shejo8511/diagnosys.git` (URL credentials,
if any, excluded from inspection output). Local branch `main`; observed remote
tracking branch `origin/main`; no local tags. No fetch was performed, so this is
not proof of all current remote branches/tags/forks/PR refs.

Entry worktree: 109 porcelain entries (53 M, 19 D, 37 untracked), staged 0,
72 tracked paths in the diff, +884/-2107. These prior changes are preserved.
The final checkpoint separately lists Phase 11 edits; this is NOT a clean
release candidate and no broad add/commit/reset/restore was performed.

Phase 9 `06_GIT_HISTORY_REMEDIATION_RUNBOOK.md` remains applicable: exposed
historical material was already documented; this phase does not display Git
objects or secret literals to reconfirm exposure. No claim that history is clean.

Before any separately authorized rewrite: finish external rotation/revocation;
inventory actual remote refs, forks, PRs, artifacts, caches and deployment clones;
freeze pushes/merges with all collaborators; create an encrypted access-controlled
mirror backup and preserve its hash/owner; review narrow filter rules in an
isolated mirror; verify migration hashes, application diff and all gates; obtain
repository/security/release approval and a clone replacement plan.

After the coordinated operation, require fresh-clone/remote-ref secret scans,
revoked-key rejection evidence, branch-protection restoration and cache/clone
invalidation. Reusing old clones can reintroduce removed objects. Secret values
must never be printed in replacement maps, terminal history or tickets.

HISTORY_REWRITE_PERFORMED=NO.
COORDINATED_MANUAL_ACTION_REQUIRED=YES.
No BFG/filter-repo/rebase/force-push, Git staging, commit or remote mutation.
