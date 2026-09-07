# Phase 6 transaction boundaries

| Operation | Classification | Boundary and rationale | File/database coordination |
| --- | --- | --- | --- |
| Company registration | `ATOMIC_REQUIRED` | User and Company form one linked account graph and are created in one service transaction | media directory is created after DB writes; a filesystem failure rolls DB rows back but a directory itself may remain |
| Company + linked-user edit | `ATOMIC_REQUIRED` | both authorization scopes are checked and both models update together | uploaded-field storage keeps existing Django semantics; no speculative storage transaction added |
| Managed password change | `SINGLE_WRITE` inside atomic service | one credential update, kept at the protected application boundary | none |
| Patient get/create | `ATOMIC_REQUIRED` | authorized company lookup plus reuse/create is one logical operation | none |
| Patient exam get/create | `ATOMIC_REQUIRED` | company/patient/type coherence is checked before reuse/create | none |
| Start exam session | `ATOMIC_REQUIRED` | patient plus exam orchestration must not leave only part of the clinical graph | legacy folder creation is explicit; database rollback cannot remove an already created empty folder |
| ExamSample creation | `ATOMIC_REQUIRED` | authorization/coherence and insert share a protected boundary | caller owns any external file semantics |
| Selection, diagnostics and narrative | `ATOMIC_REQUIRED` | complete requested sample set is authorized before the first write; all sample/exam changes then commit together | none |
| Capture | `FILE_DB_COORDINATION` | authorization and decoding precede a JPEG write; sample insertion remains atomic | on exception, a newly created target file is removed; a pre-existing target is never deleted. Directory creation and overwritten-file bytes cannot be transactionally rolled back |
| Report generation | `FILE_DB_COORDINATION` | scoped render/write and `exam_url` update form one service operation | on failure after writing, a new PDF is removed or previous PDF bytes are restored; filesystem and PostgreSQL still do not share a true transaction |
| Selectors and age calculation | `NO_TRANSACTION_REQUIRED` | read-only/pure operations | none |
| Membership/location form saves | `SINGLE_WRITE` | unchanged simple adapter/form operations; no gratuitous transaction introduced | normal Django field behavior |

Nested atomic services use Django savepoints. Transactions reduce partial
database state; they are not presented as distributed transactions with the
filesystem. The documented compensations are deliberately small and preserve
successful legacy paths.

`TRANSACTION_BOUNDARY_STATUS = PASS`
