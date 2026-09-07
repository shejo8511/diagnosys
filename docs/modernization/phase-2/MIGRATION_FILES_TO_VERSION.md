# Migration files to version

## Validation result

`MUST_BE_VERSIONED_COUNT = 9`, all files are present, and every SHA-256 matches
the Phase 1C inventory. Each file was applied successfully on every fresh
`test_diagnosys_phase2` migration cycle.

| Path / migration | SHA-256 | Why required | Fresh evidence |
| --- | --- | --- | --- |
| `company/migrations/0027_company_custom_signature_text_and_more.py` / `company.0027` | `c6b49f583348f6a54cd407639c472d58bbe64945716b8d9cbe3621cfcb3138d8` | adds current custom-signature fields | applied OK from empty PostgreSQL |
| `exam/migrations/0003_typeexam_type_exam_url.py` / `exam.0003` | `c645a3fb426a08fb120d0647f1ca8dfb87e5ddcda6248f45a77207895d717534` | introduces current exam-type image field and is ancestor of 0004 | applied OK from empty PostgreSQL |
| `exam/migrations/0004_alter_typeexam_type_exam_url.py` / `exam.0004` | `5a3b861e9805beef7f556b2ed78c3cf3c1d9589f4b212cbdda93e74127200627` | applies current upload location/field definition | applied OK from empty PostgreSQL |
| `patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py` / `patient.0016` | `5f70d6be34a9ea3a66a581c7d990af94e1cac506c80eec3ba3efe9defb53de67` | applies current patient name and exam URL lengths | applied OK from empty PostgreSQL |
| `patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py` / `patient.0017` | `3d1f29604083bb8cf2018bf10c556962ed7e439d12b3e661b2dd369cb2bc9154` | begins required current sample-field alterations | applied OK from empty PostgreSQL |
| `patient/migrations/0018_alter_examsample_url_folder_sample.py` / `patient.0018` | `faeec60ea9215233d878a926b562a833d183a10a7dcb6dc8d822feb917a2847d` | required graph ancestor for folder length transition | applied OK from empty PostgreSQL |
| `patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py` / `patient.0019` | `1b25a6a7d77365950bdbfc54cbaf268bfd7826ba46932b81efa36951fa2b2cb1` | applies expanded sample text/path lengths | applied OK from empty PostgreSQL |
| `patient/migrations/0020_alter_examsample_sample_url_and_more.py` / `patient.0020` | `fb15e1b95ed621338cd2f0ea56ff196882a5ea4986edf6fd8e8d1f86def67704` | applies current image/path field definitions | applied OK from empty PostgreSQL |
| `patient/migrations/0021_patientexam_additional_procedures_and_more.py` / `patient.0021` | `9c071cf98c9d5e3b1f24071230e1116752efe4500e85befce9ca898c720860ad` | adds current exam reason/results/additional procedures | applied OK from empty PostgreSQL |

No migration file was edited, staged, or committed in Phase 2. These nine
untracked files must be included in the later controlled Git checkpoint.
