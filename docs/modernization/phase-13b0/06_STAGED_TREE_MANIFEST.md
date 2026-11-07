# Stable-transition index manifest

## Historical initial candidate

The explicit staging list contains only the Twisted lock line, replacement
stable policy, dependency/preproduction gate changes, focused security tests
and these nine Phase 13B.0 documents. Renamed policy/probe files require staging
both their old and new literal paths. No broad directory staging is used.

The external `13_staged_path_manifest.json` records every changed path, Git
mode, blob ID, change type and category; it also lists all materialized files.
Every frontend blob must equal HEAD, and no preserved Phase 13B document may
enter the candidate. Other backend, migration and dependency blobs stay exact.

Materialization uses `git checkout-index` into a new private directory. The
tree is rechecked after validation, alongside the 35-path preservation manifest.
No final tree ID is embedded here: doing so would change the tree itself.
Tracked unstaged Phase 13B changes are intentional and must not be staged.

## Current Phase 13B.0D candidate scope

The original 18 staging actions are preserved. The continuation adds only the
direct xhtml2pdf requirement, the report context/template correction, the explicit
report resource-policy boundary and focused regression tests. It updates the
already-staged lock and current Phase 13B.0 documentation. The additional paths are:

- `requirements/runtime.txt`
- `exam/services/reports.py`
- `exam/templates/reports/reportExam01.html`
- `exam/reporting.py`
- `tests/characterization/test_optional_report_background.py`
- `tests/characterization/test_pdf.py`
- `tests/architecture/test_pdf_import_boundary.py`
- `tests/security_hardening/test_report_resource_policy.py`
- `tests/security_hardening/test_xhtml2pdf_upstream_compatibility.py`

The external current manifest records exact blobs/modes, reviewed staging scope,
source hashes and the resulting tree ID. The expected tree has 655 files and
27 changed paths when rename source/destination paths are counted separately.
No React path, Phase 13B document, frontend dependency, migration, clinical file
or runtime artifact is added. No final tree ID is embedded in repository files.
