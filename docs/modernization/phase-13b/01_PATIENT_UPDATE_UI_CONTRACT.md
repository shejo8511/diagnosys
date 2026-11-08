# Phase 13B — Patient Update UI contract

Route: `/app/patients/:patientId/edit`. Entry is the Patient Detail edit action;
successful confirmed PATCH returns to that Patient Detail. Only identification,
full name and birthday are editable. Tenant, audit, concurrency and schema rules
remain server-controlled and unchanged.

A fresh detail request must provide a valid strong, opaque ETag before editing
can be saved. Cached data alone never authorizes Save. PATCH sends only changed
mutable fields and the exact server-issued ETag. There is no optimistic update,
automatic mutation retry or automatic conflict overwrite.

On 412, retain the accepted base, its ETag and the entire local draft. Only the
explicit comparison action fetches current server data. Reconciliation uses
three-way field comparison and requires an explicit choice for every overlapping
field. Adopting the reconciled draft never saves it: a separate Save is required.

## Direction contract

**Thesis:** a focused clinical editing task with explicit conflict decisions,
not a redesign of the Patient workflow.

**Own-world:** inherit the existing light surfaces, teal actions, system/Inter
stack, spacing tokens, native form controls and shell. No new visual system.

**Story:** load a fresh revision, edit three fields, save once, or understand and
resolve a stale write without losing local work.

**First viewport:** back navigation, “Editar paciente”, concise context, the
three persistently labeled fields and Save/Cancel. Inline conflict content
appears before the form actions and receives focus; pending/error states remain explicit.

**Form:** ordinary extension of the existing Patient Create/Detail composition;
code-led, no concept tournament or image assets. The owner selected vertically
stacked, responsive field comparisons with no unsafe preselection.

**Finish:** review desktop/mobile and keyboard states in bounded passes, obtain
the skill-required independent review and document actual evidence in the
authorized Phase 13B files. Preserve existing design-system files; the user's
write boundary excludes new PRODUCT/DESIGN/skill artifacts in the repository.

## Approval boundary

The deliverable is a staged candidate, not a commit or deployment. Production
remains unapproved. Phase 13B.0E separately committed the stable dependency/report
base; the former Twisted RC restriction is historical. The image-format allowlist,
TLS revocation, GitHub Support cleanup and npm moderate findings remain separate
production follow-ups.
