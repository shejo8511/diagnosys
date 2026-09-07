# ADR-001 — Backend technology

## STATUS

Proposed by audit; implementation not started.

## CONTEXT

DiagnoSys is a Django MVT application with nine domain models, 52 migrations, Django auth/session/forms/templates, image capture and PDF generation. Current defects are primarily authorization, coupling, dependency and data-reconciliation failures. Local scale is 62 exams/706 samples; no performance evidence demands a new runtime.

## PROBLEM

Choose a long-lived backend that preserves data/functionality and supports APIs, mobile and future image/ML without unnecessary rewrite risk.

## ALTERNATIVES

1. Django + DRF.
2. FastAPI.
3. NestJS.
4. ASP.NET Core.
5. Spring Boot.

## DECISION

Modernize to **Python 3.13.15, Django 5.2.17 LTS and DRF 3.16.x** in the existing application, via incremental cases of use.

## RATIONALE

Django preserves ORM migrations, password hashes, sessions, forms and templates, while DRF adds use-case APIs/OpenAPI. Python is the best fit for current Pillow/PDF and possible ML. Other stacks are capable but turn an already high-risk security/data task into a full rewrite.

## CONSEQUENCES

- Positive: lowest data/parity risk, one stack, gradual security fixes.
- Negative: existing coupling must be actively removed; sync performance must be measured.
- The version jump is gated by characterization tests, not performed immediately.

## RISKS

- Treating “keep Django” as permission to retain unsafe views.
- Third-party PDF/image compatibility with target runtime.
- Django 5.2 support ends April 2028; plan Django 6.2 LTS review.

## MIGRATION_IMPACT

Option A/strangler internal. Establish real baseline (4.2.6 or 5.1.4), test each supported upgrade step, then 5.2 LTS. No backend rewrite.
