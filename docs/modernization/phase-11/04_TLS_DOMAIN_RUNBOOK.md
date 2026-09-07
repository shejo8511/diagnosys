# TLS and domain runbook — manual only

Placeholder FQDN: `app.example.invalid`. No DNS edits, certificate request,
certificate/private-key generation, storage or provider calls occurred here.
Real FQDN, issuer, renewal agent and infrastructure owner remain unconfigured.

1. Network owner approves the FQDN and resolves A/AAAA to the intended ingress;
   verify both families, routing, authorization for issuance and any CAA policy.
2. Security owner selects the approved ACME/managed issuer and challenge method.
   Provision through that owner-controlled system, outside repository/build
   trees. Do not paste certificate/key contents into tickets or shell history.
3. Install full chain and matching key through the secret/certificate service.
   Key directory restrictive; key typically 0600 owned by the Nginx master
   account, or narrowly authorized 0640 group access where required. Workers
   and the application account need no read access to private keys.
4. Render `scripts/render_nginx.py` with exact FQDN, certificate/key paths and
   the same body-size value as Django. Include result inside nginx.conf `http`
   with `mime.types`. Renderer rejects injection/unknown placeholders and
   preserves Nginx `$variables`; do not use unrestricted envsubst.
5. On the authorized host, `nginx -t` must PASS with actual files. Reload only
   after checking chain, names, validity, permissions and rollback configuration.
   Reference supports TLS 1.2/1.3 and disables TLS session tickets.
6. Validate from outside with verified TLS, no `-k`:

```sh
curl --head --max-time 10 http://app.example.invalid/app/login
curl --head --max-time 10 https://app.example.invalid/app/login
openssl s_client -connect app.example.invalid:443 \
  -servername app.example.invalid -verify_hostname app.example.invalid \
  -verify_return_error </dev/null
python scripts/production_smoke.py --base-url https://app.example.invalid
```

The expected HTTP Location uses the canonical FQDN, never an untrusted Host.
Verify ALLOWED_HOSTS and exact HTTPS CSRF origin match; `/app/`, `/api/`, `/ws/`
are same-origin. Browser acceptance: Secure session/CSRF cookies, no mixed
content, same-origin `wss:`, no wildcard origins, working legacy camera/UI,
and no duplicate/conflicting security headers.

Renewal: owner schedules issuer renewal, a staging/dry-run renewal exercise,
chain/permissions validation, `nginx -t` and controlled reload. Monitor leaf and
chain expiry daily; proposed warning/critical thresholds 30/14 days require
operator approval and alert-routing test. Keep evidence of successful renewal
without key material. On renewal failure retain a still-valid approved chain;
do not disable TLS verification or fall back to HTTP.

Rollback: restore the last reviewed proxy configuration and still-valid,
noncompromised certificate through its owner; `nginx -t`, reload, repeat probes.
If no valid certificate exists, hold traffic/maintenance and repair issuance.
HSTS makes an HTTP-only rollback ineffective for existing browsers.

Local validation boundary: Nginx 1.30.4 cached image by digest, syntax and real
routing tested with loopback HTTP listener substitutions and certificate-file
directives removed. No certificate exists in that fixture. Real TLS handshake,
certificate matching, DNS, renewal and external reachability are MANUAL/PENDING,
not claimed as automated PASS.
