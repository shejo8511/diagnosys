# Patient characterization

Seven tests pass.

- `createPatient` creates a company-linked patient and calculates age from the
  supplied birthday.
- the same identification can be reused only within the same company lookup;
  the helper returns the existing row.
- `createPatientExam` reuses the same patient/type/company/date combination.
- the patient-exam list for user A includes exam A and excludes exam B.
- patient AJAX search returns patient A's synthetic name and ISO birthday.
- the same search does not reveal patient B to user A.
- current patient and patient-exam model ordering is by ID.

No patient edit/detail endpoint exists in the current URL map. The Phase 3
authorization policy must be applied if such endpoints are introduced.

`patient/forms.py` is not used by these flows and remains uncovered; it contains
a legacy import issue recorded in the coverage report. It was not changed.
