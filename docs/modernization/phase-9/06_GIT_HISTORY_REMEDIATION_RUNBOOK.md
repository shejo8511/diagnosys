# Phase 9 coordinated Git history remediation runbook

`HISTORY_REWRITE_PERFORMED = NO`

History rewriting invalidates object IDs and every existing clone. It must be a
separately authorized, scheduled team operation after secret rotation; deleting
text from history never revokes a credential.

1. Create a fresh encrypted, access-controlled mirror backup and record its
   checksum/owner/retention without copying loose secret files into the ticket.
2. Inventory every remote, branch, tag, pull request, release artifact, fork,
   CI cache, package and deployment clone. Freeze merges/pushes for the window.
3. Complete and evidence external rotation/revocation first using the Phase 9
   rotation runbook.
4. In a disposable protected mirror, use an approved secret scanner plus Git
   object/path analysis to identify exact object IDs and paths. Do not paste
   secret values into shell history, replacement maps or reports.
5. Prepare narrowly scoped `git-filter-repo` candidate rules: path removal for
   secret-only artifacts and an access-controlled replacement map only when
   literal removal is required. Review effects on all refs before execution.
6. Run the candidate only in the disposable mirror. Compare branches/tags,
   application files, protected migration hashes, build/test gates and a full
   post-rewrite secret scan. Preserve signed-release implications explicitly.
7. Obtain repository-owner, security, deployment and team approval. Announce
   exact freeze, force-push, CI cache invalidation and clone disposal steps.
8. Force-push rewritten branches/tags in the coordinated window; update branch
   protections only for the minimum approved interval, then restore them.
9. Invalidate CI workspaces/caches, deployment clones and open PR branches.
   Require contributors to archive/discard old clones and make fresh clones;
   merging an old clone can reintroduce the removed objects.
10. Rescan all remote refs and a fresh clone, rerun backend/frontend/security
    gates, verify revoked credentials fail, and publish only non-secret evidence.

Contingency: if structural application history is damaged before publication,
abort and restore refs from the protected mirror backup. If a bad rewrite was
already published, keep credentials revoked, refreeze pushes, coordinate the
specific ref restoration/new corrected rewrite, and invalidate clones again.
Never solve rollback by restoring an exposed active credential.

Do not run BFG, `git filter-repo`, rebase or force push from the current dirty
worktree. Phase 9 intentionally performed none of them.
