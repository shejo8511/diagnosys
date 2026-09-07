# Phase 9 production proxy architecture

## Same-origin reference topology

```text
Browser -- HTTPS :443 --> Nginx
                          |-- /app/    -> /srv/diagnosys/frontend/app/index.html
                          |-- /static/ -> /srv/diagnosys/static/
                          |-- /api/    -> HTTP app on 127.0.0.1:8000
                          |-- /ws/     -> Daphne/ASGI on 127.0.0.1:8001
                          |-- /media/  -> 404
                          `-- other    -> legacy Django on 127.0.0.1:8000
```

Nginx is the single reference proxy. The versionable template is
`deploy/nginx/diagnosys.conf.template`. The deployment renderer must substitute
the real server name and certificate/key paths; the repository contains no
certificate or private key.

Port 80 only redirects to HTTPS. Ports 8000/8001 must bind loopback or a private
network protected from clients. This network restriction is mandatory before
`TRUST_PROXY_HEADERS=true` may be set. Nginx overwrites `Host`,
`X-Forwarded-Proto` and `X-Forwarded-For` with trusted values and removes an
incoming request ID; Django generates the canonical UUID. It does not append an
untrusted client forwarding chain.

`/app` redirects to `/app/`; Vite builds with base `/app/`, and `try_files`
falls back to `/app/index.html` for history routes. `/api/` uses the HTTP
upstream. `/ws/` uses the ASGI upstream with HTTP/1.1 Upgrade/Connection,
original Origin and the same trusted forwarding contract. Existing authenticated,
tenant-scoped and Origin-validated consumer behavior remains unchanged.

Clinical `/media/` is an explicit 404. Images and PDFs remain available only
through authenticated and tenant-authorized Django/API adapters. `/static/` is
the only direct asset alias.

## Headers and transport ownership

Nginx is authoritative on every public route for HSTS (31536000 seconds,
without subdomains or preload), `nosniff`, strict-origin referrer policy and
frame denial. Equivalent upstream headers are hidden to prevent duplicates.
The `/app/` location repeats inherited headers and adds its route-specific CSP.
Django hardening remains enabled as defense in depth for unsupported/direct
topologies, but direct public backend access is prohibited.

`includeSubDomains` requires proof that every relevant subdomain is HTTPS.
Preload requires an explicit deployment-owner decision and remains open.

## Body-size and deployment inputs

The template uses a bounded `client_max_body_size 3m`. It is above Django's
current default request-memory threshold and covers characterized synthetic
captures, but no approved maximum real capture sample is available.

`CAPTURE_REQUEST_SIZE_POLICY_REQUIRES_FINAL_PRODUCT_VALUE`.

Before deployment, measure valid device payloads (including Base64 overhead),
select a documented product maximum, validate Nginx and Django limits together,
and test just-below/just-above behavior. Unlimited bodies are prohibited.

Required operational inputs are a real HTTPS hostname, matching
`DJANGO_ALLOWED_HOSTS` and `DJANGO_CSRF_TRUSTED_ORIGINS`, real externally
managed TLS certificate/key paths, private upstream reachability, and an
independent rate-limit HMAC secret.
