# Phase 7 API data-exposure matrix

| Domain/data | Classification | API exposure decision |
| --- | --- | --- |
| API version, pagination links, CSRF token | `PUBLIC` transport data | exposed only where required by protocol/bootstrap |
| current User id, username, names, email | `AUTHENTICATED` | current/authorized managed user only |
| password input | `SECRET` | write-only serializer input; never represented/logged |
| password hash, session key, Django secret/config | `SECRET` | never serialized |
| Company id, profile, contact, location names, plan name | `TENANT_PRIVATE` | current authorized Company only |
| Company ownership/audit foreign keys | `INTERNAL` | not writable or represented |
| Patient identity, birthday, age | `CLINICAL_SENSITIVE` | authorized tenant list/detail/create only |
| Patient Company/audit foreign keys | `INTERNAL` | server-derived; not client-writable or represented |
| Exam patient/type/date/narrative/diagnosis | `CLINICAL_SENSITIVE` | scoped summary/detail/action responses |
| Exam Company/audit foreign keys | `INTERNAL` | server-derived; not client-writable or represented |
| Sample name/date/selection/diagnostic | `CLINICAL_SENSITIVE` | only within authorized Exam detail/actions |
| `sample_url`, `url_folder_sample`, `exam_url` storage values | `INTERNAL` | never serialized directly |
| sample image and PDF bytes | `CLINICAL_SENSITIVE` | authorized domain-resource routes only |
| server `Path`, MEDIA_ROOT/BASE_DIR and filesystem errors | `INTERNAL` | never serialized |
| TypeExam id/name/description | `AUTHENTICATED` catalog | represented only as needed inside authorized Exam flows |

Serializers use explicit field declarations. Tenant IDs supplied by clients
are not accepted for Patient, Exam, Sample, Capture or Report operations.

`API_DATA_EXPOSURE_STATUS = PASS`
