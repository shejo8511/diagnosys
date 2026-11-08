# Persisted artifact inventory

| Field | Writer | Meaning and consumer |
| --- | --- | --- |
| `PatientExam.exam_url` | Report service | Existing report media URL; report regeneration and authorized file delivery |
| `ExamSample.sample_url` | Capture through sample service | Exact image media name/URL; report rendering and authorized image delivery |
| `ExamSample.url_folder_sample` | Capture through sample service | Exact persisted sample folder; used with basename only when sample_url is absent |
| `ExamSample.name` | Capture through sample service | Stored basename and display label |

There is no `ExamSample.folder_sample` field. Historical schema evolution is
preserved, including Patient migrations 0001, 0005, 0007, 0016 and 0020.

Legacy report URLs use the media prefix followed by the owner and historical
folder. Capture stores paths relative to MEDIA_ROOT with a leading slash.
The historical folder contains exam ID, identification, display name and date.
The references survive demographic changes, date changes and display-name changes.

The report service formerly ignored those references and rebuilt both report
and image directories. Domain delivery already used stored references after
tenant authorization. Templates used the service's reconstructed image prefix.

`start_exam_session` still prepares an unused legacy directory. Its
`ExamSession.media_directory` has no consumer in capture or reporting. That
preparation is outside the authorized source paths and remains unchanged.
It does not determine the corrected capture/sample/report storage identity.
No claim is made that every directory-creation side effect has been modernized.
