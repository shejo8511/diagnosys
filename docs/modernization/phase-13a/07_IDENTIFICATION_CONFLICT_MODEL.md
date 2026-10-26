# Race-safe identification conflicts

No global or per-Company database uniqueness constraint exists, and none is
added. Existing historical duplicates are not merged, rewritten or deleted.

Update inherits the same API CharField normalization as create. Both domain
services use exact equality, with no new trimming/case-folding algorithm.
An explicitly supplied identification matching another Patient in the same
Company produces 409 patient_identification_conflict, including existing
duplicates when the field is explicitly resubmitted. Name/birthday-only updates
do not introduce a new identification uniqueness requirement.

The Company row serializes create lookup/insertion and update conflict checks.
If update wins, a concurrent create reuses that Patient. If create wins, update
conflicts without changing its Patient/revision. Two creates reuse one row.
No query checks another Company's matching identification.
