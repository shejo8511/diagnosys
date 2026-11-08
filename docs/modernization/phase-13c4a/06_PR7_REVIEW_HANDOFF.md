# PR #7 corrective review handoff

F01 requires review of the new staged resolver, capture/report integration,
template binding and regression tests. It is not closed in the published PR:
no corrective commit or push is authorized by this phase.

F02 has a private proposed body patch that adds the omitted migration:
`security_audit/migrations/0002_patient_update_catalog.py`.
It adds the `patient.updated` event and `patient_update` scope, updates their
frozen database constraints, and preserves prior catalog values. The proposal
also retains the existing Patient 0022 and security_audit 0003 descriptions.
The body patch has not been applied.

PR readiness requires a separately approved corrective commit, publication and
independent re-review. Merge and production remain unapproved. Deployment
automation is UNKNOWN; historical TLS revocation is a production blocker;
GitHub Support cleanup is pending. npm moderate findings, the explicit image
allowlist, legacy GET search deprecation and search-bucket downgrade handling
remain separate follow-ups.
