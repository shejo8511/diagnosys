# Phase 1B — Migration reconciliation

Date: 2026-08-29
PostgreSQL migration records: 72
Project filesystem migration files: 52
Untracked migration files: 9
Missing source files recorded by PostgreSQL: 2

## Missing migration source recovery

The missing PostgreSQL records are:

- `patient.0016_alter_examsample_diagnostic_and_more`
- `patient.0017_patientexam_additional_procedures_and_more`

Recovery searched all branches, tags, reachable history, full-history path results, reflog entries, deleted/renamed paths, and unreachable Git commit trees/objects. There is only the `main`/`origin/main` branch, no relevant tag, and no exact path or blob for either file in reachable or unreachable history.

`MIGRATION_SOURCE_NOT_RECOVERABLE`

No migration was generated, reconstructed, guessed, restored, or marked as a replacement. There is therefore no original commit, original path, or source checksum to cite. This is a critical blocker even though the current filesystem graph can be loaded.

## Nine untracked migrations

All nine files compile, are recorded as applied in PostgreSQL, and their described schema effects are present. The three company/exam files form unambiguous linear continuations and must be versioned after the owner approves the migration-history resolution. The six patient files participate in a parallel/overlapping `0016`/`0017` history whose other source files are unavailable, so they remain conflicting rather than being added blindly.

| APP | NAME | DEPENDENCY | OPERATIONS | APPLIED | SCHEMA EFFECT | MODEL ALIGNMENT | CONFLICT | STATUS |
|---|---|---|---|---|---|---|---|---|
| company | `0027_company_custom_signature_text_and_more` | company `0026` | Add custom-signature text and enable flag | Yes | Present | Current models aligned | No | `VALID_AND_MUST_BE_VERSIONED` |
| exam | `0003_typeexam_type_exam_url` | exam `0002` | Add exam-type image field | Yes | Present | Current models aligned | No | `VALID_AND_MUST_BE_VERSIONED` |
| exam | `0004_alter_typeexam_type_exam_url` | exam `0003` | Change image upload location | Yes | Present | Current models aligned | No | `VALID_AND_MUST_BE_VERSIONED` |
| patient | `0016_alter_patient_full_name_alter_patientexam_exam_url` | patient `0015` | Increase patient full-name and exam URL lengths | Yes | Present | Current models aligned | Yes: parallel `0016` record lacks source | `CONFLICTING` |
| patient | `0017_alter_examsample_diagnostic_alter_examsample_name_and_more` | current patient `0016` | Alter diagnostic, name, and folder fields | Yes | Present | Current models aligned | Yes: parallel `0017` record lacks source | `CONFLICTING` |
| patient | `0018_alter_examsample_url_folder_sample` | current patient `0017` | Increase sample-folder length | Yes | Present | Current models aligned | Inherits unresolved branch | `CONFLICTING` |
| patient | `0019_alter_examsample_diagnostic_alter_examsample_name_and_more` | patient `0018` | Increase diagnostic, name, sample URL, and folder lengths | Yes | Present | Current models aligned | Inherits unresolved branch | `CONFLICTING` |
| patient | `0020_alter_examsample_sample_url_and_more` | patient `0019` | Change sample URL to image field and retain expanded folder field | Yes | Present | Current models aligned | Inherits unresolved branch | `CONFLICTING` |
| patient | `0021_patientexam_additional_procedures_and_more` | patient `0020` | Add reason, results, and additional-procedures fields | Yes | Present | Current models aligned | Overlaps missing historical `0017` name/effect | `CONFLICTING` |

### File checksums

| File | SHA-256 |
|---|---|
| company `0027` | `c6b49f583348f6a54cd407639c472d58bbe64945716b8d9cbe3621cfcb3138d8` |
| exam `0003` | `c645a3fb426a08fb120d0647f1ca8dfb87e5ddcda6248f45a77207895d717534` |
| exam `0004` | `5a3b861e9805beef7f556b2ed78c3cf3c1d9589f4b212cbdda93e74127200627` |
| patient current `0016` | `5f70d6be34a9ea3a66a581c7d990af94e1cac506c80eec3ba3efe9defb53de67` |
| patient current `0017` | `3d1f29604083bb8cf2018bf10c556962ed7e439d12b3e661b2dd369cb2bc9154` |
| patient `0018` | `faeec60ea9215233d878a926b562a833d183a10a7dcb6dc8d822feb917a2847d` |
| patient `0019` | `1b25a6a7d77365950bdbfc54cbaf268bfd7826ba46932b81efa36951fa2b2cb1` |
| patient `0020` | `fb15e1b95ed621338cd2f0ea56ff196882a5ea4986edf6fd8e8d1f86def67704` |
| patient `0021` | `9c071cf98c9d5e3b1f24071230e1116752efe4500e85befce9ca898c720860ad` |

## Conclusion

- `MISSING_MIGRATIONS_RECOVERED = NO`
- `RECOVERY_SOURCE = MIGRATION_SOURCE_NOT_RECOVERABLE`
- `VALID_UNTRACKED_MIGRATIONS = 3`
- `CONFLICTING_UNTRACKED_MIGRATIONS = 6`
- `MIGRATION_GRAPH = BLOCKED`

`showmigrations --plan` successfully loads the 70 currently available graph nodes and reports them applied. That runtime success does not resolve the two additional database records whose source and dependencies cannot be independently verified.
