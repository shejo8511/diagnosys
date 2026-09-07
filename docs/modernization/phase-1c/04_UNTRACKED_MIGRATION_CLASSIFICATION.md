# Phase 1C — Untracked migration classification

Date: 2026-08-29

## Final classification

All nine untracked migrations were used by the successful fresh migrate. Every file is a dependency or ancestor in the current linear graph, and their combined final effects reproduce the current schema. Intermediate alterations that are superseded later are still required to traverse this unsquashed graph.

| Migration | USED_BY_FRESH_MIGRATE | SCHEMA_EFFECT | REQUIRED_FOR_CURRENT_STATE | CONFLICT_TYPE | FINAL_RECOMMENDATION |
|---|---|---|---|---|---|
| company.0027_company_custom_signature_text_and_more | YES | Adds current custom-signature fields | YES | NONE | MUST_BE_VERSIONED |
| exam.0003_typeexam_type_exam_url | YES | Introduces current exam-type image field | YES, as ancestor of 0004 | NONE | MUST_BE_VERSIONED |
| exam.0004_alter_typeexam_type_exam_url | YES | Applies current upload location | YES | NONE | MUST_BE_VERSIONED |
| patient.0016_alter_patient_full_name_alter_patientexam_exam_url | YES | Applies current patient name/exam URL lengths | YES | HISTORICAL_NAME_BRANCH_ONLY | MUST_BE_VERSIONED |
| patient.0017_alter_examsample_diagnostic_alter_examsample_name_and_more | YES | Begins current sample-field alterations | YES | HISTORICAL_NAME_BRANCH_ONLY | MUST_BE_VERSIONED |
| patient.0018_alter_examsample_url_folder_sample | YES | Transitional folder-length alteration | YES, as graph ancestor | INHERITED_HISTORICAL_AMBIGUITY_ONLY | MUST_BE_VERSIONED |
| patient.0019_alter_examsample_diagnostic_alter_examsample_name_and_more | YES | Applies expanded sample text/path lengths | YES | INHERITED_HISTORICAL_AMBIGUITY_ONLY | MUST_BE_VERSIONED |
| patient.0020_alter_examsample_sample_url_and_more | YES | Applies current image/path field definitions | YES | INHERITED_HISTORICAL_AMBIGUITY_ONLY | MUST_BE_VERSIONED |
| patient.0021_patientexam_additional_procedures_and_more | YES | Adds current patient-exam result fields | YES | HISTORICAL_EFFECT_OVERLAP_ONLY | MUST_BE_VERSIONED |

MUST_BE_VERSIONED = 9
LEGACY_REDUNDANT = 0
REQUIRES_REBASELINE = 0
UNKNOWN = 0

The former conflicting classification described historical ambiguity in the already-populated database, not a conflict in the current forward graph. The empty-database migrate proves the six patient files form a valid, necessary chain. The two unavailable database-only names remain historical evidence and were not fabricated.

No Git add, commit, rename, migration generation, or migration edit was performed.

## Historical database-only records

- patient.0016_alter_examsample_diagnostic_and_more — source unavailable.
- patient.0017_patientexam_additional_procedures_and_more — source unavailable.

Neither is present in, or required by, the current filesystem dependency graph.

## Complete current migration inventory

| APP | MIGRATION_NAME | PATH | SHA-256 | TRACKED_OR_UNTRACKED | DEPENDENCIES | OPERATIONS |
|---|---|---|---|---|---|---|
| company | 0001_initial | company/migrations/0001_initial.py | a857e0b776df9677c53b998c63dce34c998cd03083f63d138b162bd4f4f01c4c | TRACKED | auth.__first__ | Create model Membership; Create model Company |
| company | 0002_alter_membership_create_by_and_more | company/migrations/0002_alter_membership_create_by_and_more.py | 499bafe79fdc3be080aed615eb6fe164220bbe0b7d8235f41ac065751baac1af | TRACKED | auth.__first__, company.0001_initial | Alter field create_by on membership; Alter field update_by on membership |
| company | 0003_alter_membership_name | company/migrations/0003_alter_membership_name.py | f87f0075b98523293cccca375a48a7e82acba1d8070b371e1dae03e04af19364 | TRACKED | company.0002_alter_membership_create_by_and_more | Alter field name on membership |
| company | 0004_alter_membership_create_by_and_more | company/migrations/0004_alter_membership_create_by_and_more.py | 1ebb4859b4ab76a41b6b363a6619d35d65f660563ebdd57d884d3a9c89d9fcea | TRACKED | auth.__first__, company.0003_alter_membership_name | Alter field create_by on membership; Alter field update_by on membership |
| company | 0005_alter_company_logo | company/migrations/0005_alter_company_logo.py | af3f6a965ca4eab54bb70e11079d86c77457e10b9a1ae99a58bae3cb912b37e5 | TRACKED | company.0004_alter_membership_create_by_and_more | Alter field logo on company |
| company | 0006_alter_company_logo | company/migrations/0006_alter_company_logo.py | def052aaa2b0f22c0d656ddd804401f6246e571f4323f093ac42383a8d784c57 | TRACKED | company.0005_alter_company_logo | Alter field logo on company |
| company | 0007_alter_company_logo | company/migrations/0007_alter_company_logo.py | 1aac94212bfa8e7efd85a53318181fa87fa0dd71279f1b13d373e7616ddff4a5 | TRACKED | company.0006_alter_company_logo | Alter field logo on company |
| company | 0008_alter_company_logo | company/migrations/0008_alter_company_logo.py | d4161e391618b134c87d732b9bd7431dc9c6f05775421cac78a1ce72b7b0291c | TRACKED | company.0007_alter_company_logo | Alter field logo on company |
| company | 0009_alter_company_logo | company/migrations/0009_alter_company_logo.py | 9f0240308c4e0354d64d766fea9ca66aaf91cc05e4f52cd887e3a7f1014861a8 | TRACKED | company.0008_alter_company_logo | Alter field logo on company |
| company | 0010_alter_company_logo | company/migrations/0010_alter_company_logo.py | a5d9101450504b5954478262520669cb33a9c29438a029496ef9c14e576937bd | TRACKED | company.0009_alter_company_logo | Alter field logo on company |
| company | 0011_remove_company_logo_company_url | company/migrations/0011_remove_company_logo_company_url.py | e9515676e03fb5e486e6b8565471eb932a28dae258e888098725522fa40b7846 | TRACKED | company.0010_alter_company_logo | Remove field logo from company; Add field url to company |
| company | 0012_rename_url_company_logo | company/migrations/0012_rename_url_company_logo.py | b87d858e278643462f44a791363256d62aab3573c18a31638ae5fd1193f5c133 | TRACKED | company.0011_remove_company_logo_company_url | Rename field url on company to logo |
| company | 0013_alter_company_logo | company/migrations/0013_alter_company_logo.py | 898b58453352e520b87437b139bff043dbd24935f116d822eb23fc122ea99796 | TRACKED | company.0012_rename_url_company_logo | Alter field logo on company |
| company | 0014_alter_company_logo | company/migrations/0014_alter_company_logo.py | 1ca007ee680eb84b83c1415f76316a3f439768f96511a62412a3995e55abb330 | TRACKED | company.0013_alter_company_logo | Alter field logo on company |
| company | 0015_alter_company_logo | company/migrations/0015_alter_company_logo.py | ac175fa5c77484cd7da4bed5c3d7851ceba2813b0eeeffb4ddab7254fc249e65 | TRACKED | company.0014_alter_company_logo | Alter field logo on company |
| company | 0016_alter_company_logo | company/migrations/0016_alter_company_logo.py | 9c300d0a4341d24b884a8bc273ed98b0d46bfcaeb8faf6623487c862a4e197f2 | TRACKED | company.0015_alter_company_logo | Alter field logo on company |
| company | 0017_alter_company_logo | company/migrations/0017_alter_company_logo.py | 679b43d8e26fd688df41e82fa8179a4a84ce4afde17828d3d1bc7b0934ebdd63 | TRACKED | company.0016_alter_company_logo | Alter field logo on company |
| company | 0018_alter_company_logo | company/migrations/0018_alter_company_logo.py | 083570eec1aa4191330bba1893af3beec82e7bba00fdfce526b32ba7a74c093e | TRACKED | company.0017_alter_company_logo | Alter field logo on company |
| company | 0019_country | company/migrations/0019_country.py | fd73c5b0c9964174e4aec341171e3cf8113a8873c8438a8b66ef82d16f695332 | TRACKED | auth.__first__, company.0018_alter_company_logo | Create model Country |
| company | 0020_province | company/migrations/0020_province.py | bde75684d80dc6670574749f2ca820b220804d9645f4cf66c1459679ddb44739 | TRACKED | auth.__first__, company.0019_country | Create model Province |
| company | 0021_city | company/migrations/0021_city.py | 64271e8a7ef02492b6931779df6ddcf49a2ab6613b8c18df4cdd6a11cd28c565 | TRACKED | auth.__first__, company.0020_province | Create model City |
| company | 0022_city_provincie | company/migrations/0022_city_provincie.py | f62d296fde1afaf767ea5554d7ef1823199a6ba1264fb12f8fda50480647c094 | TRACKED | company.0021_city | Add field provincie to city |
| company | 0023_city_country | company/migrations/0023_city_country.py | 2f8e8af77cc515d6f809130aff5e0f978f75a064f5f8218c803d17b5c73d05e7 | TRACKED | company.0022_city_provincie | Add field country to city |
| company | 0024_alter_city_country_alter_city_provincie_and_more | company/migrations/0024_alter_city_country_alter_city_provincie_and_more.py | d264e26b1d5240adbe51f576c9ee75cb9845f7a0090faf83d8ff4fc512138d62 | TRACKED | company.0023_city_country | Alter field country on city; Alter field provincie on city; Alter field country on province |
| company | 0025_rename_provincie_city_province_alter_country_name | company/migrations/0025_rename_provincie_city_province_alter_country_name.py | 0d60f39dc25b795992e6002f50712aa191b3649d44cf12915133ce47073463a3 | TRACKED | company.0024_alter_city_country_alter_city_provincie_and_more | Rename field provincie on city to province; Alter field name on country |
| company | 0026_company_city_company_country_company_province_and_more | company/migrations/0026_company_city_company_country_company_province_and_more.py | 480070171df7d2e59c2f16246788bd3ba7d33889e492b5265c73b1184e749cff | TRACKED | company.0025_rename_provincie_city_province_alter_country_name | Add field city to company; Add field country to company; Add field province to company; Alter field name on city; Alter field name on country; Alter field name on province; Create constraint unique_country_province_ciudad on model city; Create constraint unique_country_province on model province |
| company | 0027_company_custom_signature_text_and_more | company/migrations/0027_company_custom_signature_text_and_more.py | c6b49f583348f6a54cd407639c472d58bbe64945716b8d9cbe3621cfcb3138d8 | UNTRACKED | company.0026_company_city_company_country_company_province_and_more | Add field custom_signature_text to company; Add field enable_custom_signature to company |
| exam | 0001_initial | exam/migrations/0001_initial.py | 03a2b66a69194e4c2d2c4a3e20bd5a1463624145104f2b7381fb4244a296b155 | TRACKED | auth.__first__ | Create model TypeExam |
| exam | 0002_alter_typeexam_create_by_alter_typeexam_update_by | exam/migrations/0002_alter_typeexam_create_by_alter_typeexam_update_by.py | 6dc74f48c5cee3f0f020f850364a9fdf0d85c8e63f2e8e35c76da9ba5cd5b52d | TRACKED | auth.__first__, exam.0001_initial | Alter field create_by on typeexam; Alter field update_by on typeexam |
| exam | 0003_typeexam_type_exam_url | exam/migrations/0003_typeexam_type_exam_url.py | c645a3fb426a08fb120d0647f1ca8dfb87e5ddcda6248f45a77207895d717534 | UNTRACKED | exam.0002_alter_typeexam_create_by_alter_typeexam_update_by | Add field type_exam_url to typeexam |
| exam | 0004_alter_typeexam_type_exam_url | exam/migrations/0004_alter_typeexam_type_exam_url.py | 5a3b861e9805beef7f556b2ed78c3cf3c1d9589f4b212cbdda93e74127200627 | UNTRACKED | exam.0003_typeexam_type_exam_url | Alter field type_exam_url on typeexam |
| patient | 0001_initial | patient/migrations/0001_initial.py | 10aaf478136dacd7b3eea2cc85ba2b12e52a5d720fe1f0f922d50ae3a01f3d9b | TRACKED | auth.__first__, company.0001_initial | Create model PatientExam |
| patient | 0002_patient_alter_patientexam_options_and_more | patient/migrations/0002_patient_alter_patientexam_options_and_more.py | 6fc0b18a4c978d9962076d7f7c0b8c5c5a41e884a28eb4c197aa7095b2719757 | TRACKED | exam.0002_alter_typeexam_create_by_alter_typeexam_update_by, company.0004_alter_membership_create_by_and_more, auth.__first__, patient.0001_initial | Create model Patient; Change Meta options on patientexam; Remove field age from patientexam; Remove field birthday from patientexam; Remove field company from patientexam; Remove field date_exam from patientexam; Remove field diagnostic from patientexam; Remove field full_name from patientexam; Remove field identification from patientexam; Add field date_time_exam to patientexam; Add field type_exam to patientexam; Alter field create_by on patientexam; Alter field exam_url on patientexam; Alter field update_by on patientexam; Create model PatientExamSample; Add field patient to patientexam |
| patient | 0003_remove_patient_date_exam | patient/migrations/0003_remove_patient_date_exam.py | 166b61346fbcf7745c232db7f49875ff0f552f88500d007c140457f1af3a7db4 | TRACKED | patient.0002_patient_alter_patientexam_options_and_more | Remove field date_exam from patient |
| patient | 0004_patientexam_company | patient/migrations/0004_patientexam_company.py | e54666b0a59df7098cfdb60e9e0782e507659b6bfc3ba96b7cecc44d84c1a7e4 | TRACKED | company.0004_alter_membership_create_by_and_more, patient.0003_remove_patient_date_exam | Add field company to patientexam |
| patient | 0005_alter_patientexam_exam_url | patient/migrations/0005_alter_patientexam_exam_url.py | 1708de052a8b152ee1e3435ee9aee84be765a4372d38172e609a900ca1fe5e75 | TRACKED | patient.0004_patientexam_company | Alter field exam_url on patientexam |
| patient | 0006_remove_patientexam_date_time_exam_and_more | patient/migrations/0006_remove_patientexam_date_time_exam_and_more.py | e56ec92986d6e0257773b026a0b0e1557320b00d4661772b1b567d28f3b62dc8 | TRACKED | patient.0005_alter_patientexam_exam_url | Remove field date_time_exam from patientexam; Add field date_exam to patientexam |
| patient | 0007_examsample_delete_patientexamsample | patient/migrations/0007_examsample_delete_patientexamsample.py | d7a23f6c4efea798f49b39d1cc93fd232b5707361b2135c0bd3be312aa9d55cc | TRACKED | exam.0002_alter_typeexam_create_by_alter_typeexam_update_by, auth.__first__, patient.0006_remove_patientexam_date_time_exam_and_more | Create model ExamSample; Delete model PatientExamSample |
| patient | 0008_examsample_name | patient/migrations/0008_examsample_name.py | d0a85e02d5729ad6718f6d07334e118834d7fa539360cfb9390545bbbf72b442 | TRACKED | patient.0007_examsample_delete_patientexamsample | Add field name to examsample |
| patient | 0009_examsample_company | patient/migrations/0009_examsample_company.py | 1a03e6d971e829affff3b3fdc2e40ae4078c603fe4eff0d5ff180e8cbfbb630b | TRACKED | company.0004_alter_membership_create_by_and_more, patient.0008_examsample_name | Add field company to examsample |
| patient | 0010_examsample_select | patient/migrations/0010_examsample_select.py | 44c96ec83b27bb3d2d48faf06e360a11df4ea58712469bbc71629bad8995cd61 | TRACKED | patient.0009_examsample_company | Add field select to examsample |
| patient | 0011_examsample_diagnostic | patient/migrations/0011_examsample_diagnostic.py | c6bfd31b364a677fd6bed04d087fbe1ab052e6a621fb05a7c5c2c7902d2adbf3 | TRACKED | patient.0010_examsample_select | Add field diagnostic to examsample |
| patient | 0012_alter_examsample_sample_url | patient/migrations/0012_alter_examsample_sample_url.py | f5e2ad0b933e3a999736964d8cbb7eaa1004b84e227dc82209d712865b063c54 | TRACKED | patient.0011_examsample_diagnostic | Alter field sample_url on examsample |
| patient | 0013_alter_examsample_diagnostic | patient/migrations/0013_alter_examsample_diagnostic.py | a87edc89119459b033a882f637493ec2e0143885c197079d586cda0e3422462a | TRACKED | patient.0012_alter_examsample_sample_url | Alter field diagnostic on examsample |
| patient | 0014_patientexam_diagnostic_general | patient/migrations/0014_patientexam_diagnostic_general.py | 3613a8473ee236407100fbcfe215a80079d57edbec45cbfb53b9ac27484fdb7e | TRACKED | patient.0013_alter_examsample_diagnostic | Add field diagnostic_general to patientexam |
| patient | 0015_alter_patient_identification | patient/migrations/0015_alter_patient_identification.py | f60c73780153553a0bb2342539b9a63fd4c621ec53cab398338b4d13c92f126c | TRACKED | patient.0014_patientexam_diagnostic_general | Alter field identification on patient |
| patient | 0016_alter_patient_full_name_alter_patientexam_exam_url | patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py | 5f70d6be34a9ea3a66a581c7d990af94e1cac506c80eec3ba3efe9defb53de67 | UNTRACKED | patient.0015_alter_patient_identification | Alter field full_name on patient; Alter field exam_url on patientexam |
| patient | 0017_alter_examsample_diagnostic_alter_examsample_name_and_more | patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py | 3d1f29604083bb8cf2018bf10c556962ed7e439d12b3e661b2dd369cb2bc9154 | UNTRACKED | patient.0016_alter_patient_full_name_alter_patientexam_exam_url | Alter field diagnostic on examsample; Alter field name on examsample; Alter field url_folder_sample on examsample |
| patient | 0018_alter_examsample_url_folder_sample | patient/migrations/0018_alter_examsample_url_folder_sample.py | faeec60ea9215233d878a926b562a833d183a10a7dcb6dc8d822feb917a2847d | UNTRACKED | patient.0017_alter_examsample_diagnostic_alter_examsample_name_and_more | Alter field url_folder_sample on examsample |
| patient | 0019_alter_examsample_diagnostic_alter_examsample_name_and_more | patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py | 1b25a6a7d77365950bdbfc54cbaf268bfd7826ba46932b81efa36951fa2b2cb1 | UNTRACKED | patient.0018_alter_examsample_url_folder_sample | Alter field diagnostic on examsample; Alter field name on examsample; Alter field sample_url on examsample; Alter field url_folder_sample on examsample |
| patient | 0020_alter_examsample_sample_url_and_more | patient/migrations/0020_alter_examsample_sample_url_and_more.py | fb15e1b95ed621338cd2f0ea56ff196882a5ea4986edf6fd8e8d1f86def67704 | UNTRACKED | patient.0019_alter_examsample_diagnostic_alter_examsample_name_and_more | Alter field sample_url on examsample; Alter field url_folder_sample on examsample |
| patient | 0021_patientexam_additional_procedures_and_more | patient/migrations/0021_patientexam_additional_procedures_and_more.py | 9c071cf98c9d5e3b1f24071230e1116752efe4500e85befce9ca898c720860ad | UNTRACKED | patient.0020_alter_examsample_sample_url_and_more | Add field additional_procedures to patientexam; Add field exam_reason to patientexam; Add field results to patientexam |
