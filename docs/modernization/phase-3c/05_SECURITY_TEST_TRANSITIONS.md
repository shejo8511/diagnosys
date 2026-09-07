# Phase 3C security test transitions

## Converted known failures

All 13 strict known-failure executions were converted only after remediation:

- nine CSRF executions now reject missing tokens without mutation;
- anonymous generic clinical media now redirects without file bytes;
- anonymous WebSocket, foreign-room WebSocket, and untrusted-Origin WebSocket
  connections are denied.

There are no `xfail` or `KNOWN_*` markers remaining under `tests/`.

## New Phase 3C security coverage

Twenty-eight normal test executions were added:

- 9 legitimate known-finding CSRF-token operations;
- 2 logout missing/valid-token security cases;
- 3 WebSocket owner/superuser/nonexistent-room cases;
- 4 media owner/cross-tenant/superuser/unreferenced cases;
- 10 global-list and route cases, including parametrized staff and legacy
  paths.

Security count therefore moved from 60 total (47 pass, 13 xfail) to 88 normal
passes.

## Expected characterization changes

Five existing assertions were updated to the intended secure contract:

- three WebSocket behavior tests now use an authenticated Company owner,
  trusted Origin, and the database-backed Company room;
- logout now requires POST and reverses to canonical `/user/signin/` after
  removal of the `/exam/` alias;
- a non-superuser Company list request now receives 404 instead of a home
  redirect.

No characterization or security test was deleted, weakened, or skipped.
