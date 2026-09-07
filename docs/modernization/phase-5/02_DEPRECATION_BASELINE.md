# Phase 5 deprecation baseline

Captured in the verified `.venv-phase4` environment before any dependency or
runtime upgrade.

## Commands and results

| Command | Result |
| --- | --- |
| `python -Wd manage.py check` with guarded test settings | PASS; 0 Django system-check issues |
| `pytest tests/ -q -W default` | 152 passed in 123.06 seconds |

The commands used only `test_diagnosys_phase2` on PostgreSQL localhost:5434 and
the process-owned temporary media tree.

## Warning classification

| Warning | Owner | Classification | Phase 5 disposition |
| --- | --- | --- | --- |
| `<frozen importlib._bootstrap>:283: load_module() is deprecated` | Third-party PDF import path | `THIRD_PARTY_WARNING` | Expected to disappear or change with the PDF stack; verify in Stage B and on Python 3.13. |
| `channels/http.py: import cgi` and `cgi is deprecated` | Channels 3.0.5 | `THIRD_PARTY_WARNING` | Python 3.13 removes `cgi`; Stage A must eliminate this blocker before Stage D. |
| implicit cleanup of the guarded `TemporaryDirectory` at interpreter exit | Test-settings lifecycle | `PROJECT_TEST_HARNESS_RESOURCE_WARNING` | Non-functional interpreter-shutdown warning; track after Django/Python upgrades and do not globally suppress. |

## Counts

| Category | Count |
| --- | --- |
| Django deprecation warnings | 0 |
| Python deprecation warnings in project-owned runtime code | 0 |
| Project-owned compatibility warnings | 0 |
| Third-party deprecation warnings | 2 distinct |
| Test-harness resource warnings | 1 distinct |

No warning filter was added or relaxed.

`DEPRECATION_BASELINE_STATUS = PASS`
