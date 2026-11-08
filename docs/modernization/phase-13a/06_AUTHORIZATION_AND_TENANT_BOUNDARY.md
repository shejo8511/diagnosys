# Authorization and tenant boundary

Reuse patients_accessible_by and companies_manageable_by. Ordinary actors are
scoped through Patient → Company → User. Staff alone does not expand scope.
Superusers retain platform-wide access. Disabled, foreign and absent Patient
IDs produce the same 404 error.

The adapter performs an authorized read for rate-limit context. The service
independently reauthorizes and locks the Patient; it does not trust a supplied
Company or a previously authorized model instance. No ownership field is
accepted in PATCH. No PII or foreign resource details appear in conflicts.

Session authentication, CSRF middleware and server-generated request IDs remain
the existing architecture. No new authentication mechanism is introduced.
