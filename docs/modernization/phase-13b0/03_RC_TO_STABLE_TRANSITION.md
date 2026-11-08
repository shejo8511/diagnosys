# RC to stable policy transition

## Current Phase 13B.0D dependency candidate

The current continuation retains Twisted 26.10.0 and additionally updates
Autobahn 26.7.1 to 26.10.1, cbor2 5.9.0 to 6.1.0, pypdf 6.21.2 to 7.0.0,
and xhtml2pdf 0.2.17 to 0.2.28. cbor2 is required by Autobahn on CPython.
The direct xhtml2pdf requirement and the corresponding lock pins change.
ReportLab 4.4.10, pyHanko 0.36.2, pyhanko-certvalidator 0.31.4 and all other
pins remain unchanged. No signing extra or new runtime dependency is selected.
The fresh installation includes all 59 approved lock pins, including retained
packages that xhtml2pdf now treats as optional. Frontend dependencies do not change.

The exact xhtml2pdf wheel has SHA-256
`67b9f3dcb5597322d984621343b96c7044c91e4ca70eebf090292d6bfc96d6a2`.
PyPI provenance is ABSENT, not verified. The owner's accepted binding is the
official origin, exact hash, wheel inventory and 42 Python files matching tag
`v0.2.28`, commit `b55eda5d0fba57af26fb29b78a1433d6c27b1712`.
Autobahn and cbor2 use the previously verified private platform builds from
their exact official source artifacts; the Python package versions remain exact.

## Historical initial Phase 13B.0 scope

Only the Twisted line changes in `requirements/phase5.lock.txt`. The existing
runtime/test requirements already use that constraint file and need no edit.
All 58 other package pins and both frontend package manifests remain unchanged.

`security/twisted_stable_policy.json` replaces the RC-only policy. Active
enforcement requires the exact stable version, wheel hash and publisher, empty
advisory exceptions, complete fresh audits and runtime probes. The RC review
checkpoint, hard deadline, grace period and prerelease-specific production
prohibition are removed. Newer releases do not reactivate the RC availability
blocker; findings affecting this pinned stable version still fail closed.

The six upstream advisories remain explicitly mapped. Reviewed upstream
metadata still names rc1 as the first patch for five and no first patch for
the IMAP wildcard advisory; those historical facts are not install fallbacks
or exceptions. Behavioral proof remains mandatory for all six fixes.

Missing/invalid audit output, network failure, metadata drift, mismatched
version/hash/provenance, omitted/failed probes and unapproved or unmapped
findings cannot become zero findings. No prerelease may appear in the lock.
Successful markers are now `DEPENDENCY_SECURITY_GATE=PASS` and
`PREPRODUCTION_AUTOMATED_GATE=PASS`; neither permits deployment.
