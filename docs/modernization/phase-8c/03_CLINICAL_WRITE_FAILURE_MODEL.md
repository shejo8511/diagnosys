# Phase 8C clinical write failure model

Patient Create is not idempotent at the transport layer. The client therefore
never automatically retries the mutation and never claims that button
disabling is distributed idempotency.

| Failure point | What is known | UI/recovery behavior |
| --- | --- | --- |
| local required/presentation validation | no request started | field errors; user edits and submits |
| CSRF bootstrap fails | POST did not start | conservative connectivity error; no replay |
| backend 400 validation | server rejected input | associate allowlisted field details; user edits |
| missing/expired session | write rejected or result unconfirmed | global login recovery; no replay; memory form is lost on navigation/reload |
| CSRF 403 | write rejected | sanitized security message; refresh/re-authenticate; no replay |
| 409 Company-context conflict | write rejected | sanitized Company-context message; no retry loop |
| network failure during POST | server may have committed | “No se pudo confirmar”; instruct user to inspect Patient list before retry |
| backend 5xx | result may be unavailable | sanitized service message; no automatic retry |

The frontend never says “el paciente no fue creado” after an ambiguous network
failure. A manual retry may safely resolve to the server's get-or-create result
in normal sequential use, but concurrent uniqueness is not guaranteed by a
client claim. The user should first inspect the list/detail.

Unsaved values live only in React component memory. Reload, session redirect,
or explicit Cancel discards them; they are not copied into URL state,
localStorage, sessionStorage, logs, or an optimistic cache record.

`AUTOMATIC_MUTATION_RETRY = NO`

`NETWORK_AMBIGUITY_HANDLED = YES`

`CLINICAL_WRITE_FAILURE_MODEL_STATUS = PASS`
