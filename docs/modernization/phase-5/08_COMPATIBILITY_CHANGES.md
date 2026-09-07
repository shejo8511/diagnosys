# Phase 5 compatibility changes

## Application source

No application source file required a compatibility modification for Django
5.2, Python 3.13, Channels 4, Daphne 4, Pillow 12, ReportLab 4, or xhtml2pdf
0.2.17.

| File | Line/area | Dependency | Old API | New API | Why | Tests |
| --- | --- | --- | --- | --- | --- | --- |
| NONE | N/A | N/A | N/A | N/A | Existing application code already used supported APIs. | all 153 tests and startup gates |

`COMPATIBILITY_FILES_MODIFIED = NONE`

No settings were relaxed, no report template was edited, and no consumer,
authorization rule, model, form, view, URL, domain, or business workflow was
refactored in Phase 5.

## Test change

| File | Area | Dependency boundary | Previous coverage gap | Change | Classification | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| `tests/characterization/test_pdf.py` | canonical synthetic report regression | xhtml2pdf / ReportLab / Pillow / pypdf | existing tests covered creation and authorization but not stable page/text/image semantics | added valid magic/non-zero response, one-page, normalized extractable labels and synthetic values, and image-XObject assertions | `UNCOVERED_COMPATIBILITY_BOUNDARY`; not an expectation weakening | passed first on legacy PDF stack, then on Stage B and final Python 3.13 stack |

The initial assertion normalized whitespace because the unchanged legacy
renderer split a label at a layout boundary. Expected words and synthetic data
were retained. No complete binary hash is used, no clinical record is used, and
no security expectation changed.

## Requirements and documentation

- `requirements/runtime.txt`: direct Phase 5 runtime pins plus exact lock
  constraint.
- `requirements/test.txt`: canonical test entrypoint and test-tool pins.
- `requirements/phase5.lock.txt`: complete 57-package resolved environment.
- `requirements.txt`: remains the valid runtime entrypoint created in Phase 4;
  no Phase 5 edit was necessary.
- `docs/modernization/phase-5/`: staged evidence and final handoff only.

## Static security regression review

| Prior boundary | Result |
| --- | --- |
| executable `csrf_exempt` | none in application Python |
| unsafe clinical-media static serving | none; media remains behind `protected_media`; only DEBUG-gated static assets use Django helper |
| anonymous WebSocket access | denied with 4401; tenant denial remains 4403 |
| hardcoded production secret | none; `SECRET_KEY` is required from environment |
| production DEBUG | `settings_production.DEBUG = False` |
| runtime SQLite fallback | none; shared settings require PostgreSQL environment values |
| Redis/Celery bootstrap or settings | none introduced |
| channel layer | in-memory and unchanged |

Tenant scoping, media authorization, WebSocket authentication/origin isolation,
CSRF, session, password, upload, ORM-filter, form, URL, and timezone behavior are
covered by the unchanged security/characterization expectations.

`COMPATIBILITY_CHANGE_STATUS = PASS`
