# Phase 3D Git secret-history remediation plan

## Current finding

The current working-tree scan found required environment references and
synthetic test values, but no embedded private-key block or active application
reference to the external private-key artifact. The artifact exists outside the
project root and its contents were deliberately not opened.

Git path history includes the shared settings file. A working-tree scan cannot
prove that earlier revisions, reflogs, forks, CI artifacts or developer clones
do not contain former credentials. Rotation of the external private key and any
historical Django/database credentials has not been evidenced.

Secrets already rotated with verifiable external evidence: **none**. Phase 3D
removed the former working-tree literals in favor of required environment
configuration, but source-code removal is not credential rotation. Known
affected locations/classes are the historical shared settings file, the
external private-key artifact, any prior diagnostic output that displayed old
settings, and downstream clones/remotes/caches/artifacts that may retain old
Git objects. No secret value is reproduced in this plan.

Therefore:

- `GIT_SECRET_HISTORY_CLEANUP = REQUIRED`
- `EXTERNAL_PRIVATE_KEY_ROTATION = REQUIRED_BEFORE_PRODUCTION`

## Coordinated remediation runbook

1. Assign owners for Django signing keys, database accounts, external signing
   keys and any mail/cloud/API credentials; inventory identifiers without
   copying secret values into tickets or Git.
2. Revoke or rotate exposed/uncertain credentials in their authoritative
   systems and record time, owner and validation evidence in the security
   system of record.
3. Freeze merges and take a recoverable mirror backup under restricted access.
4. In a disposable mirror, scan every branch and tag with an approved secret
   scanner and review the settings history. Treat findings as sensitive output.
5. Build reviewed `git filter-repo` path/replacement rules in an access-
   controlled location. Never commit the replacement map or secret material.
6. Rewrite affected refs, rescan all refs and verify the application/test gates
   against a fresh clone of the rewritten repository.
7. Force-update the coordinated remote refs during an announced maintenance
   window. Do not perform a unilateral force push from this working tree.
8. Invalidate old CI caches/artifacts, protected downloads and deployment
   bundles; require every collaborator and runner to discard old clones and
   reclone.
9. Verify revoked credentials can no longer authenticate and new credentials
   work only from their intended secret manager/deployment identity.
10. Preserve approvals, scanner summary, affected-ref list, rotation evidence
    and fresh-clone gate results without preserving any secret value.

History rewriting alone is not secret revocation. Production remains blocked
until both rotation and coordinated cleanup have independent evidence.
