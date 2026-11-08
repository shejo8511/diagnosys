# Actual existing Patient flows

Before implementation, inspection found only legacy list/search routes and the
API list/detail/get-or-create surfaces. The unused PatientForm is not an active
edit flow. Characterization tests were added before implementing the service.

The domain get-or-create uses exact identification equality within an authorized
Company, returns the first match without replacing any demographics, and records
PATIENT_REUSED. Otherwise it creates a Patient with derived age and actor IDs.
There is no database uniqueness constraint. API CharField transport validation
trims text; the domain service does not add normalization.

Phase 13A preserves those rules. Its only creation hardening is acquiring the
same Company row lock as update before lookup/creation. Related Exam/Sample rows
are not modified by Patient Update.

Regression coverage: existing Patient API/services/characterization suites plus
test_patient_existing_flows.py (exact domain lookup, API trim/reuse,
representation, ownership, no demographic/related-record changes on reuse).
Existing React list/detail/create are tested unchanged.
