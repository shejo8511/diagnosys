# Coverage report

The final coverage execution completed with `57 passed, 22 xfailed`.

## Package coverage

| Scope | Covered / statements | Coverage |
| --- | ---: | ---: |
| TOTAL | 1146 / 1567 | **73.13%** |
| user app | 107 / 224 | **47.77%** |
| company app | 397 / 475 | **83.58%** |
| patient app | 254 / 288 | **88.19%** |
| exam app | 388 / 580 | **66.90%** |

These package totals include migrations loaded by the fresh-database cycle.
Runtime hotspots give a more conservative signal: `user/views.py` 35%,
`company/views.py` 63%, `patient/views.py` 81%, `exam/views.py` 63%, and
`exam/consumers.py` 69%.

## Critical paths not covered

- successful and failing branches of user registration, including company logo
  and filesystem creation;
- many catalog error/pagination branches and administrative list behavior;
- `patient/forms.py` (unused by mapped flows and currently import-fragile);
- PDF error handling, legacy download helper, and unreachable/shadowed exam
  endpoints;
- capture/PDF malformed input and filesystem failure behavior;
- Channels group-add/send/disconnect exception paths;
- recovery and concurrency behavior for duplicate same-day exam creation.

Coverage was not inflated with tests unrelated to business or security risk.
The JSON report was written outside the repository to
`/tmp/diagnosys_phase2_coverage.json`.
