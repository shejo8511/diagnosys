# Stable artifact contract

The selected design is PERSISTED_STABLE_REFERENCES with no schema change.

Existing reports reuse `PatientExam.exam_url` exactly. Each selected sample is
resolved independently from `ExamSample.sample_url`. Only if that field is
absent may the exact persisted folder plus stored basename be used. An invalid
or missing nonempty sample URL never falls back to another image.

When there is no persisted report location, capture and report generation share
`company-<Company.pk>/exam-<PatientExam.pk>` beneath the configured exam media
root. Reports use `report.pdf`; captured JPEGs use the existing capture ordinal.
Once a report reference exists, later captures use its persisted parent.
Existing images are neither moved nor renamed.

New artifact storage identity contains no Patient identification, name,
birthday, TypeExam display name or regeneration date. Legacy names may still
contain old values: their exact stored locations are retained without parsing
those values or comparing them to current demographics.

Authorization precedes resolution. The resolver accepts server-owned records,
requires a dedicated media root and containment under exam storage, and rejects
remote URLs, traversal, encoded path ambiguity, symlinks and non-image sample
references. File existence alone does not authorize a path. There is no glob,
directory search or broad fallback.

A genuinely missing selected sample raises ReportGenerationError. The report
API returns its existing neutral 409 invalid_state response. It must not produce
a successful report with that sample silently missing. Renderer failures retain
the prior report; persistence/audit failure restores its previous bytes.
Successful regeneration overwrites the same persisted report path.

Renderer resource policy and size/count/depth budgets are unchanged. The
resolver's image MIME check is not a product upload-format allowlist; the
explicit accepted-image-format policy remains a separate production follow-up.
