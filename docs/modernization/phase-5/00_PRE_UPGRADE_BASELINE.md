# Phase 5 pre-upgrade baseline

Captured on 2026-08-29 before any Phase 5 dependency, runtime, source, test, or
canonical-requirements change.

## Repository identity and working tree

| Field | Value |
| --- | --- |
| Branch | `main` |
| HEAD | `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Staged paths | 0 |
| Porcelain status entries | 94 |
| Tracked diff paths | 72 |
| Untracked physical files | 149 |
| Phase 5 source/dependency changes at capture | 0 |

The worktree is intentionally dirty. It contains pre-existing user work,
completed but uncommitted modernization work, generated/cache files, the
read-only SQLite reconciliation artifact, and protected clinical-media status.
No `add`, commit, reset, restore, checkout, stash, clean, merge, rebase, or push
operation was performed.

The canonical path-by-path provenance remains
`docs/modernization/phase-4/07_CHECKPOINT_MANIFEST.md`:

- 154 `FILES_SAFE_TO_VERSION` paths from completed audited work;
- 9 protected migrations separately classified `READY_TO_VERSION`;
- 42 generated/data paths that must not be versioned;
- 21 legacy artifacts that must be preserved temporarily.

The 13 mixed-provenance paths requiring manual hunk review are:

1. `company/templates/list_patient.html`
2. `exam/consumers.py`
3. `exam/templates/reports/reportExam01.html`
4. `exam/templates/stream/listExams.html`
5. `exam/templates/stream/streamExam.html`
6. `exam/views.py`
7. `exam_core/settings.py`
8. `exam_core/urls.py`
9. `patient/urls.py`
10. `patient/views.py`
11. `requirements.txt`
12. `user/templates/home.html`
13. `.gitignore`

Phase 5 may add new provenance classifications but must not reinterpret prior
user changes as Phase 5 work.

## Runtime baseline to reproduce

| Component | Version / result |
| --- | --- |
| Python | 3.11.16 |
| Django | 5.1.4 |
| PostgreSQL | 17.5 |
| Channels | 3.0.5 |
| Daphne | 3.0.2 |
| Full suite | 152 passed |
| Security gate | PASS |
| Coverage | 78.39% |

These values are Phase 4 evidence and are not treated as newly reproduced until
Gate 1 completes.

## Backup gate

The previously approved backup root remains on a FileVault-encrypted volume.
FileVault is on, the root and snapshot directories are mode `0700`, artifacts
are mode `0600`, and every entry in the original `CHECKSUMS.sha256` revalidated.

A new non-destructive Phase 5 worktree snapshot was created under the same
approved policy:

| Field | Value |
| --- | --- |
| Snapshot directory | `/Users/shejo8511/DiagnoSys-Backups/phase5-20260829T223904-0500` |
| Archive | `diagnosys-phase5-worktree.tar.gz` |
| SHA-256 | `75b7fa693eadf95815db99c766c6c94c413d0e64cfac04d98556ee170bc52d41` |
| Virtual environments included | NO |
| Python/tool caches included | NO |
| Checksum verification | PASS |

No source artifact was modified or deleted to create the snapshot.

## Protected migration fingerprints

| Path | SHA-256 | Result |
| --- | --- | --- |
| `company/migrations/0027_company_custom_signature_text_and_more.py` | `c6b49f583348f6a54cd407639c472d58bbe64945716b8d9cbe3621cfcb3138d8` | MATCH |
| `exam/migrations/0003_typeexam_type_exam_url.py` | `c645a3fb426a08fb120d0647f1ca8dfb87e5ddcda6248f45a77207895d717534` | MATCH |
| `exam/migrations/0004_alter_typeexam_type_exam_url.py` | `5a3b861e9805beef7f556b2ed78c3cf3c1d9589f4b212cbdda93e74127200627` | MATCH |
| `patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py` | `5f70d6be34a9ea3a66a581c7d990af94e1cac506c80eec3ba3efe9defb53de67` | MATCH |
| `patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | `3d1f29604083bb8cf2018bf10c556962ed7e439d12b3e661b2dd369cb2bc9154` | MATCH |
| `patient/migrations/0018_alter_examsample_url_folder_sample.py` | `faeec60ea9215233d878a926b562a833d183a10a7dcb6dc8d822feb917a2847d` | MATCH |
| `patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | `1b25a6a7d77365950bdbfc54cbaf268bfd7826ba46932b81efa36951fa2b2cb1` | MATCH |
| `patient/migrations/0020_alter_examsample_sample_url_and_more.py` | `fb15e1b95ed621338cd2f0ea56ff196882a5ea4986edf6fd8e8d1f86def67704` | MATCH |
| `patient/migrations/0021_patientexam_additional_procedures_and_more.py` | `9c071cf98c9d5e3b1f24071230e1116752efe4500e85befce9ca898c720860ad` | MATCH |

`PROTECTED_MIGRATIONS = 9/9 PRESENT, 9/9 UNCHANGED`

## Gate 0 decision

`GATE_0_STATUS = PASS`

The existing backup is available and valid, the Phase 5 snapshot is checksummed,
repository provenance is recorded, and protected migration hashes match Phase 4.
