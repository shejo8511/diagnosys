# Phase 3D security audit-trail plan

## Events to capture

- Authentication success/failure, logout, lockout/rate-limit action and session
  revocation.
- User creation, role/permission change, password reset/change and account
  activation/deactivation.
- Company/tenant membership and security-configuration changes.
- Patient or exam create/update/delete decisions, sample selection/change,
  capture creation/deletion, report generation and protected media/report
  access.
- Authorization denials, CSRF failures, invalid tenant/resource relationships
  and administrative exports.
- Deployment/security changes: secret/key rotation identifier, settings release,
  migration application and security-gate result.

## Minimum event schema

Each immutable event should contain UTC timestamp, event type/version, outcome,
request/correlation identifier, authenticated actor surrogate, tenant surrogate,
target type plus non-clinical surrogate, source/application component and a
small reason code. Administrative events should include the initiating actor
and approved change/ticket reference.

Never include passwords, tokens, cookie values, private keys, full request or
response bodies, captured images/PDFs, diagnostic text, patient names,
identification numbers or filesystem paths. IP/user-agent collection requires
a privacy/retention decision and should be minimized or pseudonymized.

## Integrity and operations

- Send events to append-only centralized storage separate from application
  operators, with encryption, access review and tamper-evident retention.
- Define clinical/legal retention and deletion rules before choosing storage.
- Alert on high-risk patterns while avoiding patient/exam values in alert labels.
- Provide audited, least-privilege search access and record audit-log reads.
- Handle sink outages explicitly: security administration may fail closed;
  ordinary clinical workflow needs a reviewed buffered/fail-open strategy.
- Add tests for event emission, redaction, tenant isolation, duplicate retries
  and sink failure before enforcement.

Phase 3D removed 106 active diagnostic `print()` calls from sensitive view and
task modules and replaced user-visible exception details with generic errors.
It intentionally did not turn ad-hoc output into logs; structured audit and
operational logging must follow this data-minimizing design.
