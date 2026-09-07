# Phase 9 React CSP policy

`REACT_CSP = ENFORCED` on Nginx `/app/` responses.

```text
default-src 'self';
script-src 'self';
style-src 'self';
img-src 'self' blob:;
connect-src 'self';
frame-src blob:;
object-src 'none';
base-uri 'self';
form-action 'self';
frame-ancestors 'none'
```

The production build uses external hashed JS/CSS and a same-origin `/app/`
base. `script-src` therefore needs only self: no inline script and no eval.
Styles are emitted as a self-hosted stylesheet. Images use same-origin
authorized endpoints and temporary Blob URLs, hence `blob:` only on `img-src`.
API/WebSocket traffic is same-origin, hence `connect-src 'self'`. The selected
PDF viewer uses a Blob URL in a frame, hence `frame-src blob:`; plugin/object
PDF execution remains prohibited. Base URL, form target and framing are
restricted. `data:` is not required.

Static tests parse the Nginx route, assert all required directives, and reject
`unsafe-inline`, `unsafe-eval` and `data:`. The Vite production build and all 90
frontend tests pass under the corresponding asset assumptions. No API secret is
embedded in the policy or frontend build.

The policy is route-aware. Legacy Django templates retain inline scripts and
CDN dependencies, so applying this exact policy globally would break required
workflows. Phase 9 does not claim a deployable legacy report-only collection
endpoint and does not emit a misleading global report-only header.

`LEGACY_CSP = BLOCKED_BY_INLINE_SCRIPT_AND_CDN`

`GLOBAL_CSP_COMPLETE = NO`

Future legacy hardening must inventory/remove inline handlers/scripts and CDN
sources or introduce reviewed nonces/hashes, characterize every required legacy
workflow, then stage report-only telemetry in an approved privacy-safe sink
before enforcement. It must not weaken the already strict `/app/` policy.
