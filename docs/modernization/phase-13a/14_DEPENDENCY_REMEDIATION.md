# Phase 13A.2 dependency remediation and RC policy

This supplement governs the current dependency candidate without changing the
31 original Phase 13A implementation snapshots or their historical checkpoint.
Twisted 26.10.0rc1 is authorized only for local development, tests, security
validation, lockfile candidates and commit candidates. Production remains
prohibited. No commit or push is authorized by this phase.

## Exact Python changes

| Package | Previous pin | Candidate pin |
| --- | --- | --- |
| Twisted | 26.4.0 | 26.10.0rc1 |
| certifi | 2026.7.22 | 2026.10.19 |
| djangorestframework | 3.18.0 | 3.18.2 |
| Pillow | 12.3.0 | 13.0.0 |
| pypdf | 6.19.0 | 6.21.2 |

The remaining 54 Python lock entries retain their exact versions. Django
5.2.17, Channels 4.3.2, Daphne 4.2.3 and Python 3.13.15 remain fixed. The old
Twisted IMAP advisory exception is removed; there are no advisory exceptions.

The [official Twisted RC](https://pypi.org/project/Twisted/26.10.0rc1/)
wheel is `twisted-26.10.0rc1-py3-none-any.whl`, SHA-256
`9a8689a7ab8180b16917aa585cc4d8dafcef620162b17b8aab3719b485b321e8`.
The sdist reference hash is
`a2201fed4dd4919b0fe732aa2c4ac95e4dff3ba04cfc10b1383e7aac29005e27`;
the sdist is not used to build Twisted. No global prerelease flag is permitted.

## Review checkpoint and absolute deadline

The owner clarification distinguishes two dates, evaluated in UTC:

- **2026-11-07:** mandatory review checkpoint. The gate fails with
  `RC_REVIEW_CHECKPOINT_PENDING` if the review remains pending. This is not the
  final expiration. Only a subsequent explicit owner review may record
  `OWNER_REVIEWED_CONTINUE_TO_HARD_DEADLINE`, its actual date and the exact
  `APPROVE_TWISTED_RC_CHECKPOINT_2026_11_07` authorization in the tracked policy.
  The current checkpoint is pending; this supplement does not grant that future
  approval.
- **2026-11-18:** absolute cutoff. The gate fails on and after this date, even
  with a completed review. There is no automatic extension.
- A corrected stable release blocks the RC immediately, with no grace period.
  A changed upstream range or release inventory also requires review rather
  than silently continuing with stale assumptions.

`security/twisted_rc_policy.json` is the executable policy. Changing its version,
digest, scopes or dates cannot silently broaden the gate's exact decision.

## Mandatory dependency gate evidence

Every successful dependency gate requires a complete fresh PyPI audit of the
installed lock, all six bounded Twisted fix probes, real Daphne HTTP rejection
and WebSocket authorization tests, the approved wheel bytes and verified PyPI
Trusted Publishing provenance for `twisted/twisted`, `test.yaml`, environment
`release`. The attestation verifier is isolated tooling, not a project runtime
dependency. Set `PYPI_ATTESTATIONS_BIN` to the approved `pypi-attestations`
executable when invoking the preproduction gate.

Missing execution, incomplete or invalid JSON, skipped packages, network or
metadata failures, incorrect signatures, unapproved or unmapped advisories,
skipped probes and failed probes cannot become a zero-advisory success.
An advisory still reported for the proven fixed RC requires metadata
reconciliation; it is not allowlisted.

The six regressions cover HTTP headers, Telnet buffering, negative IMAP SEARCH
literals, XML stream limits, IRC buffering and literal IMAP wildcard handling.
Mail remains outside the application's runtime boundary; the fix probes run
in isolated subprocesses and do not add a mail service.

## Minimum npm changes

Only the direct development pins Vite 8.2.2 to 8.2.4 and Vitest 4.1.11 to
4.1.12 change in `frontend/package.json`. The lock updates Vitest's seven
exact-version companions, undici 8.10.2 to 8.12.2, and zod 4.5.4 to 4.6.6.
The latter remain transitive: undici comes through jsdom, and zod through the
React Hooks ESLint tooling. Their existing parent ranges accept these fixes.
No overrides or new direct dependencies are added. Chai and tinyrainbow retain
their baseline pins. No React UI source changes are included.

## Image acceptance and separate production followup

DiagnoSys has no explicit content-format allowlist for capture. It delegates
decoding to Pillow and saves captures as JPEG, converting RGBA to RGB; palette
and other incompatible modes may be rejected. Django's logo ImageField also
applies its existing extension validation. These acceptance rules are unchanged.

The 40-case synthetic matrix characterizes the existing encoders, reader-only
formats, modes, form validation and capture behavior on both Pillow 12.3.0 and
13.0.0. It does not approve new formats or change application validation. The
existing PDF and capture regressions also exercise xhtml2pdf 0.2.17 and
ReportLab 4.4.10. Pillow's IM-format deprecation is explicitly observed; it does
not remove IM support in this release.

**Production followup remains open:** the owner must define and approve an
explicit image content-format and size policy, including capture versus logo
inputs and treatment of legacy formats. This phase neither invents that policy
nor presents permissive decoder availability as production approval.

## Final candidate validation

The release decision requires fresh audits, backend and frontend regressions,
coverage, forward and fresh migrations, security and local proxy gates, and
preproduction validation. It additionally requires exact-path staging, fresh
materialization of that index, repeated validation and zero tracked unstaged
changes. Actual results and the immutable staged tree ID belong in the external
final receipt; this policy supplement does not itself certify completion.
