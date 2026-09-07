# Phase 11A — failure baseline

Captured 2026-09-05 before the repair. Scope: deterministic diagnosis and minimal
baseline repair only. Phase 11 Gate 2 is not authorized in this task.

## Preserved state

Git root `exam_core`, branch `main`, HEAD
`c45f19188b3b990dd2fb39a9387204199d6cf261`. Initial porcelain: 109 entries
(53 modified, 19 deleted, 37 untracked); staged paths: 0. Tracked diff:
72 files, 884 insertions, 2107 deletions. These changes belong to prior work.
No staging, commit, reset, restore, checkout, stash, clean, merge, rebase, remote
write or history operation is permitted or needed.

Observed runtime: Python 3.13.15, Django 5.2.17, Node 24.20.0, npm 11.19.0,
PostgreSQL server/client 17.11 (Homebrew). Historical PostgreSQL 17.5 references
are not the version observed here. No platform upgrade is planned.

Required Phase 9 documents 08, 11, 12 and the Phase 11 baseline were read.
The failure remains recorded in that original, unchanged Phase 11 report:
282 PASS / 1 FAIL, 381.25 seconds, gate exit 1. The second legacy login
returned 200 instead of the required test assertion 429. The focused rate suite
had passed earlier in that same gate. No retry-until-green was performed.

## Pre-repair SHA-256

| File | SHA-256 |
| --- | --- |
| `security_audit/rate_limits.py` | `c80d26e8356679599865522c25d9baea6fd19bb16aa17397efc46fb8a50f19f0` |
| `security_audit/models.py` | `65928184dfc92e058929a650182688e7ccd1a3bf06e6a8073ae7b5c93a4d1089` |
| `tests/rate_limit/test_endpoint_limits.py` | `7342b91cdd577aa4dde403983d0b9a9d469821a321af1e305b45b92dc2db8418` |
| `tests/rate_limit/test_rate_limit.py` | `d83c00dff4872f0481e1797f4f4fe0237554ba00cfaa97b6875b930dc7078ce7` |
| `exam_core/settings_test.py` | `f7599ca83b653add980c4e559a4aff3e9560a2b9e6c00ce601968e9b062924b1` |
| `exam_core/settings.py` | `313bd2600254054cb0cd46dc8a2ebbf0f8b444af2bf6df7ce971c23284c850bd` |
| Phase 11 baseline report | `33263f0a6d1149e9b2657d01c9b2c45d57a96e66227822f05526a1324add23b5` |

The 289-file source fingerprint inventory was recaptured. PostgreSQL reads used
`default_transaction_read_only=on`; normalized dump streams were hashed without
saving or displaying clinical contents. Only random restrict/unrestrict control
lines were excluded. Media was hashed, not opened for visual inspection.

| Protected artifact | SHA-256 before repair |
| --- | --- |
| `diagnosysdb` data | `de9efdae82c3662940261de011738ab4c6609add61e09c8ef384a0fe1dede544` |
| `diagnosysdb` schema | `d26670d3b31e53a7872cea45e5d4961eb3d2710954b1c15ddc46b0a4c0dbe05e` |
| SQLite | `e43821334855cec24b88ae15351c61a4dcb97281182ffc32823d1dece4c7df4d` |
| Media, 487 files | `aea985d1f9e8875160693ba0c605343192822923c32738c488dcd903207484f3` |
| `requirements.txt` | `7f0ede8f86de273980eb9064381dde9d2d9fd5f73b818b02325d1f017a4cbce3` |
| Python exact lock | `894f8e5a3b75ff757b89230484132a85430f5ab7b2dcf6c2e444ea6df64fdd29` |
| Frontend package | `57813b71b1410adadf97e0ea63a3caf0ad6e2c3737a876e15a2deeba850a2733` |
| Frontend lock | `8e32b36e582c4294cd27e2fb0d4f629cc1ccddbc988c693062b5f1d627c9100e` |
| Phase 9 security migration | `9e0f1924f4857a4f9e22e0874bcbf934a39aee9a0437e8f269d223772f771800` |

All executable diagnosis and regression use `exam_core.settings_test` and the
isolated PostgreSQL database `test_diagnosys_phase2` on `localhost:5434`, with
synthetic credentials and process-owned temporary media. No runtime secret,
real patient data or production database is an input to the tests.
