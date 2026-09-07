# Stage A — Channels and Daphne upgrade

## Before

| Component | Version |
| --- | --- |
| Python | 3.11.16 |
| Django | 5.1.4 |
| Channels | 3.0.5 |
| Daphne | 3.0.2 |
| ASGIRef | 3.8.1 |
| Twisted | 23.10.0 |
| pyOpenSSL | 23.3.0 |
| cryptography | 41.0.7 |
| pyasn1 | 0.6.1 |

The isolated environment is `.venv-phase5a`. It was built from the exact Phase
4 requirements under Python 3.11.16 and passed `pip check` before Stage A.

## Release review and application impact

Channels 4 removes deprecated Channels-owned Django ASGI wrappers, requires
explicit HTTP routing in `ProtocolTypeRouter`, and decouples Daphne. DiagnoSys
already uses Django's `get_asgi_application()` and explicitly registers the
`http` handler. Its WebSocket stack uses supported APIs:

- `ProtocolTypeRouter` and `URLRouter`;
- `AuthMiddlewareStack`;
- `AllowedHostsOriginValidator`;
- `AsyncWebsocketConsumer.as_asgi()`;
- in-memory channel layer;
- `WebsocketCommunicator` test utility.

Neither `channels` nor `daphne` is in `INSTALLED_APPS`; DiagnoSys does not rely
on Daphne's replacement `runserver` command. Daphne remains the explicit ASGI
server dependency. No settings or source compatibility change was required.

## Change

| Component | Before | After | Reason |
| --- | --- | --- | --- |
| channels | 3.0.5 | 4.3.2 | supported Channels 4 stable target; removes Python 3.13 `cgi` blocker |
| daphne | 3.0.2 | 4.2.3 | supported Daphne 4 target and mapped direct advisory fix |
| asgiref | 3.8.1 | 3.12.1 | required by Channels 4.3.2 |
| Twisted | 23.10.0 | 26.4.0 | fixes mapped high findings in the Daphne TLS closure |
| pyOpenSSL | 23.3.0 | 26.4.0 | fixes mapped critical finding |
| cryptography | 41.0.7 | 50.0.1 | required by the secure pyOpenSSL closure; fixes mapped findings |
| pyasn1 | 0.6.1 | 0.6.4 | fixes all mapped pyasn1 high findings |
| service-identity | 24.1.0 | 26.1.0 | coupled TLS closure |
| Automat | 22.10.0 | 25.4.16 | required by Twisted 26.4.0 |
| incremental | 22.10.0 | 24.11.0 | required by Twisted 26.4.0 |
| cffi | 1.16.0 | 2.1.1 | required by cryptography 50.0.1 |

Django remained 5.1.4, and the PDF direct packages remained unchanged.

An exploratory eager resolution was rejected before installation because it
would have upgraded Django prematurely. A second eager TLS-closure attempt was
also rejected atomically when Autobahn 26.7.1 introduced a `cbor2` source build
requiring an unavailable Rust compiler. No global compiler/toolchain was added.
Autobahn 23.6.2 remains compatible with Daphne 4.2.3 and has no mapped Phase 4
finding; the security-relevant TLS packages were upgraded explicitly.

## Validation

| Gate | Result |
| --- | --- |
| `pip check` | PASS |
| Django import/setup | PASS |
| WSGI import | PASS |
| ASGI import | PASS |
| Focused WebSocket characterization/security | 9 passed |
| Full suite after final Stage A dependency set | 152 passed |
| Characterization | 51 passed |
| Security baseline with `--runxfail` | 88 passed, 0 xfailed |
| Security hardening | 13 passed |
| Security release gate | PASS |
| New model changes | 0 |

The Channels 3 `cgi` deprecation warning disappeared. A temporary warning from
old `pypdf==4.0.0` against the newer cryptography API is classified as a Stage B
PDF-closure issue; it does not originate in project code and Stage B must remove
it before Python 3.13.

## Dependency audit

The isolated `pip-audit 2.10.1` tool audited `.venv-phase5a` with the ESMS
service after validation. The current feed reports 74 findings in 10 packages.
No finding remains for Channels, Daphne, Twisted, pyOpenSSL, cryptography,
pyasn1, or ASGIRef. Remaining affected packages are Django, the legacy PDF/image
closure, test-only pytest, SQLParse, Requests/urllib3, and IDNA; each is assigned
to Stages B, C, or E. Counts differ from the frozen Phase 4 snapshot because the
live advisory feed has added and normalized records; no advisory is treated as
fixed merely because an identifier/count changed.

## Infrastructure decision

| Control | Result |
| --- | --- |
| Redis installed | NO |
| channels-redis installed | NO |
| Channel layer | in-memory, unchanged |
| Celery reintroduced | NO |

`STAGE_A_STATUS = PASS`
