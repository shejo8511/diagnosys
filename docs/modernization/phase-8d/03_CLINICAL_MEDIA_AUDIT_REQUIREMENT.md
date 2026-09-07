# Phase 8D clinical-media audit requirement

Viewing a clinical Sample image is a sensitive read. Authorization and HTTP
access logs do not constitute the immutable, privacy-preserving domain audit
trail required before production.

## Future event

```text
EVENT_NAME = CLINICAL_MEDIA_ACCESSED
EVENT_REQUIRED = YES
EVENT_IMPLEMENTED = NO
PRE_PRODUCTION_BLOCKER = YES
```

The future event should record only the minimum operational metadata needed
for accountability:

- authenticated actor technical ID;
- Exam and Sample technical IDs (or an approved opaque resource reference);
- trustworthy server timestamp;
- result category such as authorized, unavailable, or denied;
- request correlation ID when approved infrastructure exists.

It must not contain image bytes, Base64, Patient name/identification, diagnosis,
storage path, filename, session key, credential, raw request/response body, or
client console data. Denied events must not become a tenant-enumeration side
channel.

The audit store still needs an approved append-only/tamper-evident design,
retention and access policy, clock/correlation source, failure behavior, and
monitoring. Phase 8D does not invent these properties, add a library, or place
sensitive values into general application logs.

Rate limiting also remains a separate open risk decision. It is not solved by
this event requirement, and Redis is not introduced.

`CLINICAL_MEDIA_AUDIT_BLOCKER = OPEN`
