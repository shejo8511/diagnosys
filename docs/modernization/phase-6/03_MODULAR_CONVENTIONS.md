# Phase 6 modular conventions

## Scope

Modularization occurs inside the existing `user`, `company`, `patient`, and
`exam` Django apps. No model, template, URL, migration, app label, or table is
moved. The Django ORM remains the persistence mechanism.

## Authorization policy

- `company.authorization` and `patient.authorization` remain the policy layer.
- every protected write service accepts an explicit `actor` and revalidates
  scope itself, even when the calling view already selected the object;
- denied direct service calls must perform no write or file operation;
- ordinary staff receives no implicit platform scope; existing superuser scope
  remains;
- views translate model/domain not-found or denied results into the existing
  HTTP behavior. Services do not raise or return `HttpResponse`.

## Selectors

Selectors are named read functions in `<domain>/selectors.py`. They may build
QuerySets, apply authorization scopes, select/prefetch related objects, return
models/querysets, and raise model `DoesNotExist`. They must not write, create
files, depend on a request, render, redirect, or return HTTP responses.

Only consumed selectors are created. A one-off trivial `.objects.get()` is not
wrapped unless it represents an authorization boundary.

## Application services

Services implement meaningful writes or orchestration. Their interfaces use
explicit actors, IDs/models, validated scalar/model values, file-like values,
and structured return values. They never accept `HttpRequest`, `request.POST`,
`request.FILES`, forms, or return `HttpResponse`.

Services may use Django models, transactions, settings-backed filesystem paths,
and domain policies/selectors. They must not import views, URL modules,
messages, render/redirect helpers, or template loaders. PDF rendering lives in
a domain-local reporting infrastructure helper injected/called by the report
service.

## Transactions and files

- multi-model Company/User registration and edit are atomic;
- patient/exam get-or-create operations are atomic to reduce partial state;
- exam/sample diagnostic updates authorize the complete requested set before
  any write and then execute atomically;
- capture coordinates a file write and database insert. On database failure it
  removes only a newly created file; a database rollback cannot generally undo
  filesystem effects;
- PDF file generation and `exam_url` persistence document their ordering and
  cleanup semantics; no distributed transaction abstraction is introduced;
- trivial single-row form saves remain outside gratuitous atomic blocks.

## Forms and views

Forms continue parsing and validating HTML input. Views retain authentication
decorators, method handling, form construction, request parsing, messages,
pagination, templates, redirects, JSON/File/HTTP responses, and exception-to-
HTTP translation. Validated values are passed explicitly to services.

Compatibility shims may remain in historical view modules for already tested
Python imports, but contain no business implementation and are documented as
debt.

## Models

Natural model metadata, relations, constraints, and local behavior remain.
Phase 6 creates no model change, migration, table rename, repository wrapper,
or alternate persistence representation.

## Reporting and WebSocket boundaries

- report generation returns bytes/path/result data; the adapter constructs an
  HTTP response and authorized delivery remains a view;
- the Channels consumer stays an authenticated transport adapter because it
  performs no clinical/database write use case;
- the in-memory channel layer remains and Redis is not introduced.

## Shared code

No `shared` or global `utils.py` module is created at this checkpoint. No
cross-domain abstraction has enough stable consumers to justify it. Small date
or compatibility helpers may remain domain-local until ownership is clear.

## Enforced dependency rules

Lightweight AST tests apply to new service/selector modules:

1. no import from any `views` module;
2. no `django.http`, render, redirect, messages, or template-loader import in
   services/selectors;
3. no HTTP request/response identifiers in service signatures/returns;
4. no ORM mutation calls in selectors;
5. authorization modules do not import views;
6. services/selectors are importable without circular-import failure;
7. no Celery/Redis runtime import and no SQLite runtime engine.

These tests do not falsely certify all historical view code as already
modular; they protect the new boundary while extraction proceeds.

`MODULAR_CONVENTION_STATUS = ADOPTED`
