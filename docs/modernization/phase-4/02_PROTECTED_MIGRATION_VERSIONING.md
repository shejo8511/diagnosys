# Phase 4 protected migration versioning

## Result

All nine untracked migrations classified `MUST_BE_VERSIONED` are present,
byte-for-byte unchanged and independently applicable from an empty PostgreSQL
database. Their recommendation is `READY_TO_VERSION`.

| Path | App / migration | SHA-256 | Tracking | Dependency | Fresh-migrate evidence | Recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| `company/migrations/0027_company_custom_signature_text_and_more.py` | `company.0027` | `c6b49f583348f6a54cd407639c472d58bbe64945716b8d9cbe3621cfcb3138d8` | untracked | `company.0026` | applied from empty PostgreSQL | READY_TO_VERSION |
| `exam/migrations/0003_typeexam_type_exam_url.py` | `exam.0003` | `c645a3fb426a08fb120d0647f1ca8dfb87e5ddcda6248f45a77207895d717534` | untracked | `exam.0002` | applied from empty PostgreSQL | READY_TO_VERSION |
| `exam/migrations/0004_alter_typeexam_type_exam_url.py` | `exam.0004` | `5a3b861e9805beef7f556b2ed78c3cf3c1d9589f4b212cbdda93e74127200627` | untracked | `exam.0003` | applied from empty PostgreSQL | READY_TO_VERSION |
| `patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py` | `patient.0016` | `5f70d6be34a9ea3a66a581c7d990af94e1cac506c80eec3ba3efe9defb53de67` | untracked | `patient.0015` | applied from empty PostgreSQL | READY_TO_VERSION |
| `patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | `patient.0017` | `3d1f29604083bb8cf2018bf10c556962ed7e439d12b3e661b2dd369cb2bc9154` | untracked | `patient.0016` | applied from empty PostgreSQL | READY_TO_VERSION |
| `patient/migrations/0018_alter_examsample_url_folder_sample.py` | `patient.0018` | `faeec60ea9215233d878a926b562a833d183a10a7dcb6dc8d822feb917a2847d` | untracked | `patient.0017` | applied from empty PostgreSQL | READY_TO_VERSION |
| `patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py` | `patient.0019` | `1b25a6a7d77365950bdbfc54cbaf268bfd7826ba46932b81efa36951fa2b2cb1` | untracked | `patient.0018` | applied from empty PostgreSQL | READY_TO_VERSION |
| `patient/migrations/0020_alter_examsample_sample_url_and_more.py` | `patient.0020` | `fb15e1b95ed621338cd2f0ea56ff196882a5ea4986edf6fd8e8d1f86def67704` | untracked | `patient.0019` | applied from empty PostgreSQL | READY_TO_VERSION |
| `patient/migrations/0021_patientexam_additional_procedures_and_more.py` | `patient.0021` | `9c071cf98c9d5e3b1f24071230e1116752efe4500e85befce9ca898c720860ad` | untracked | `patient.0020` | applied from empty PostgreSQL | READY_TO_VERSION |

The explicit Phase 4 migration probe applied all 70 available graph nodes with
the legacy Python 3.11 environment, and the complete clean-environment test run
repeated the fresh migration lifecycle before 152 passing tests. The explicit
probe database was uniquely named, contained only synthetic schema state and
was removed afterward; `diagnosysdb` was never a migration target.

No migration was edited, renamed, regenerated or staged.
