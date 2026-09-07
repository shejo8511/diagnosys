# Stage B — PDF and image runtime upgrade

## Before

Stage B used a new `.venv-phase5b` under Python 3.11.16 and Django 5.1.4.
It was installed fresh from the exact validated Stage A freeze; it did not copy
site-packages.

| Component | Version |
| --- | --- |
| xhtml2pdf | 0.2.11 |
| ReportLab | 3.6.13 |
| Pillow | 10.2.0 |
| pypdf | 4.0.0 |
| lxml | 5.1.0 |

## Regression contract added before upgrade

`tests/characterization/test_pdf.py` gained one synthetic-only regression test.
It verifies:

- successful response and PDF magic bytes;
- exactly one page for the canonical minimal report;
- extractable report title, patient identifier/name, exam name, and diagnostic;
- a generated synthetic PNG is embedded as an image XObject.

Existing tests continue to verify non-zero persisted output, temporary-media
placement, authorized owner delivery, denied anonymous/cross-tenant delivery,
and report authorization. Full binary hashes are deliberately not compared.
The new test passed against the legacy stack before Stage B. Its initial text
assertion was corrected to normalize layout whitespace after the old renderer
split a label across lines; no expected content was removed.

## Change

| Component | Before | After | Reason |
| --- | --- | --- | --- |
| xhtml2pdf | 0.2.11 | 0.2.17 | current stable, Python 3.13 testing, ReDoS fix, maintained ReportLab contract |
| ReportLab | 3.6.13 | 4.4.10 | newest secure candidate satisfying xhtml2pdf `>=4.0.4,<5` |
| Pillow | 10.2.0 | 12.3.0 | Python 3.13 support and all mapped Pillow fixes |
| pypdf | 4.0.0 | 6.16.2 | eager PDF closure; removes mapped advisories and ARC4 deprecation warning |
| lxml | 5.1.0 | 6.1.2 | pyHanko requirement and mapped fix |
| pyHanko | 0.21.0 | 0.36.2 | current compatible xhtml2pdf signing closure |
| pyhanko-certvalidator | 0.26.3 | 0.31.4 | coupled pyHanko closure |
| svglib | 1.5.1 | 2.2.0 | coupled SVG/PDF closure |
| python-bidi | 0.4.2 | 0.6.11 | xhtml2pdf 0.2.17 requires `>=0.5.0` |
| requests | 2.32.3 | 2.34.2 | PDF signing closure and mapped fixes |
| urllib3 | 2.4.0 | 2.7.0 | mapped fixes in Requests closure |
| idna | 3.10 | 3.19 | mapped fix in Requests closure |

Other small PDF transitives were resolved to compatible maintained releases.
Django, Channels, Daphne, Gunicorn, PostgreSQL driver, and project application
source were not changed.

ReportLab 5.0.1 was intentionally not selected because xhtml2pdf 0.2.17 declares
`reportlab<5`. The rendering engine was not replaced and no report template was
edited.

## Validation

| Gate | Result |
| --- | --- |
| `pip check` | PASS |
| PDF/capture/media focused tests | 21 passed |
| Canonical PDF page/text/image contract | PASS |
| PDF authorization | PASS |
| Capture characterization/security | PASS |
| Characterization | 52 passed |
| Security baseline with `--runxfail` | 88 passed, 0 xfailed |
| Security hardening | 13 passed |
| Full suite | 153 passed in 123.82 seconds |
| Security release gate | PASS |
| Project/third-party deprecation warnings in suite | 0 |
| PDF behavior change | NONE OBSERVED |

The suite count increased from 152 to 153 only because of the new PDF regression
test.

## Dependency audit

The same isolated `pip-audit 2.10.1`/ESMS audit now reports 16 findings in only
3 packages: Django 5.1.4 (10), SQLParse 0.5.3 (5), and test-only pytest 8.3.5
(1). Stage A had 74 findings in 10 packages under the same live feed. All
findings previously reported for xhtml2pdf's PDF/image/network closure are
absent because their fixed versions are installed; none was hidden or ignored.

## Decision

`STAGE_B_STATUS = PASS`

No source compatibility or template change was required. Stage C may proceed
with this exact PDF/runtime set.
