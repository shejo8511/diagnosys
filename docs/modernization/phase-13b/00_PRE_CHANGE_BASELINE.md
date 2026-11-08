# Phase 13B — pre-change baseline

## Historical implementation starting point

- Canonical workspace: `DiagnoSys-canonical`.
- Source branch: `feature/phase-13a-patient-update-contract`.
- Base commit: `d210decfbe442bab686e77aba2be82e5d301e4cb`.
- Base tree: `d40792b32a5c0258a1f56d2ff4dcc04e4960c5bc`.
- Parent and unchanged remote main: `e4bd398c26087c5f90f786f8f72561088ace1e5a`.
- 82 reachable commits; 643 committed files; clean starting worktree.
- Read-only remote query and `git fsck --full`: PASS.
- New local branch created directly from the approved base:
  `feature/phase-13b-react-patient-update-ui`.

The hash-bound Phase 13A.3D receipt was verified before branch creation.
The source branch is unchanged. No commit or push is authorized in this phase.

## Historical validation, not new Phase 13B results

The identical approved base was validated with 675 backend tests and 146
frontend tests; backend coverage was 85.47% overall and 89.96% for Patient.
Dependency, security and local proxy gates passed. Preproduction passed under
the exact time-bound Twisted RC policy. Python findings and npm vulnerabilities
were zero. These figures are baseline evidence only; Phase 13B requires fresh
worktree and exact-index validation.

## Scope and boundaries

Only Patient frontend code, necessary centralized metadata support, routes,
tests, existing styles and Phase 13B documentation may change. Backend source,
migrations, dependencies, lockfiles, legacy routes/templates and unrelated
features must remain unchanged. Tests use synthetic data and isolated services.

At the historical implementation starting point, Twisted was `26.10.0rc1`,
non-production only. Its mandatory review checkpoint
is 2026-11-07, not the final expiry. The hard deadline is 2026-11-18 with no
automatic extension. A stable fixed release blocks continued RC use earlier;
unknown metadata, provenance or audit outcomes failed closed. Official metadata
was checked before implementation; no approved stable replacement was available
at that time. This paragraph records the former policy, not the current runtime.
The image-format allowlist, TLS revocation and GitHub Support cleanup remain
separate production follow-ups.

## Current Phase 13B.2 base

BASE_SHA: `c09f582aaa6f2316a0196303c191edea0f841236`.
BASE_TREE: `d333331078390fed6b72e602e524c18785f20932`.
The local branch is `feature/phase-13b-react-patient-update-ui`; origin/main
remains `e4bd398c26087c5f90f786f8f72561088ace1e5a`. There are 83 commits and
655 committed files before the 35-path UI/documentation candidate is staged.

DEPENDENCY_REPORT_BASE: committed separately in Phase 13B.0E. That commit's
parent is the historical implementation base above. Its approved runtime uses
Twisted 26.10.0, Autobahn 26.10.1, cbor2 6.1.0, pypdf 7.0.0, xhtml2pdf 0.2.28
and ReportLab 4.4.10. The stable Twisted release superseded the former RC policy.
The committed base's 780 backend and 146 frontend passes are historical base
evidence; they do not substitute for validation of the new staged UI tree.

Phase 13B.2 permits changes to existing Phase 13B documents only. The 23 source,
test, style and route paths remain byte- and mode-frozen. Dependency manifests,
backend source, migrations and security/report policies are unchanged from this
current base. The exact staged-tree identity and results belong in the external
Phase 13B.2 receipt.

## Existing frontend characterization

- React Query detail key: `["patients", "detail", patientId]`; list prefix:
  `["patients", "list"]`. No Patient values belong in query keys or URLs.
- Detail initially stores a plain `Patient`; Create seeds that shape. Migration
  to one versioned detail shape must also remove the incompatible Create seed,
  because the unchanged POST contract supplies no ETag.
- The centralized client uses same-origin cookies, an approved error envelope,
  CSRF bootstrap for writes and a bounded `Retry-After` parser.
- Global mutation retry is disabled. Session generation checks reject results
  crossing a logout/session boundary and clear clinical caches once.
- Actual session-expiry navigation is the existing React login route, which
  exposes a legacy-signin link. Preserve this implementation; do not add a second
  redirect mechanism or migrate authentication in this phase.
- Create uses trim-only presentation normalization, required fields and length
  limits. Its existing future-date restriction is not a PATCH backend rule;
  Update must not introduce that clinical restriction. An unchanged legacy null
  birthday may be omitted from PATCH rather than forcing unrelated data entry.
- Existing presentation uses labeled native inputs, inline errors, state cards,
  teal actions, the shared shell and responsive CSS. Keep this visual language.
- Installed React Router 8.3.1 exports stable `useBlocker` for the existing data
  router. Use it for route navigation and `beforeunload` for browser exit.
- No established frontend coverage script/provider is installed. Do not add a
  coverage dependency; report metric unavailability separately from test results.

Reference: [React Router navigation blocking](https://reactrouter.com/how-to/navigation-blocking).
Installed package code, rather than a newer documentation version, was also
inspected to verify the available API.
