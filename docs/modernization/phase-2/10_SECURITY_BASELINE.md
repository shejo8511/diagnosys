# Security baseline

## Result

`tests/security_baseline/`: **28 total, 6 secure pass, 22 known security
failures, 0 unexpected failures**.

`SECURITY_BASELINE_CAPTURED = YES` does not mean the application is secure. It
means each reproduced weakness has a desired assertion that must turn green in
Phase 3.

## Reproduced findings

| ID | Desired control currently failing |
| --- | --- |
| SEC-IDOR-001 | user A cannot open company B edit resource |
| SEC-XTENANT-001 | user A cannot edit company B or user B |
| SEC-XTENANT-002 | user A exam list cannot contain exam B |
| SEC-IDOR-002 | user A cannot open exam B detail by ID |
| SEC-XTENANT-003 | user A cannot select/update sample B or exam B |
| SEC-XTENANT-004 | user A cannot attach a new sample to exam B |
| SEC-AUTHZ-001 | user A cannot change user B password |
| SEC-CSRF-001 | membership mutation without CSRF must be rejected |
| SEC-CSRF-002 | country mutation without CSRF must be rejected |
| SEC-CSRF-003 | province mutation without CSRF must be rejected |
| SEC-CSRF-004 | city mutation without CSRF must be rejected |
| SEC-CSRF-005 | exam selection/diagnostic mutation without CSRF must be rejected |
| SEC-CSRF-006 | exam-type edit without CSRF must be rejected |
| SEC-CSRF-007 | capture mutation without CSRF must be rejected |
| SEC-CSRF-008 | `videoStream` patient/exam creation without CSRF must be rejected |
| SEC-CSRF-009 | `streamExam` patient/exam creation without CSRF must be rejected |
| SEC-PDF-001 | anonymous private PDF delivery must be denied |
| SEC-PDF-002 | user A delivery of company B PDF must be denied |
| SEC-MEDIA-001 | anonymous private media delivery under runtime DEBUG route must be denied |
| SEC-WS-001 | anonymous WebSocket connection must be denied |
| SEC-WS-002 | user B cannot join company A room by room name |
| SEC-WS-003 | an untrusted WebSocket Origin must be rejected |

## Controls already passing

- patient AJAX lookup is tenant-scoped;
- patient-exam listing excludes the other tenant;
- password-change POST without CSRF is rejected because that view is not exempt;
- exam-type creation POST without CSRF is rejected;
- basic media path traversal does not return the target file;
- the static inventory confirms exactly 15 active `@csrf_exempt` decorators.

## The 15 csrf_exempt decorators

| App | View | Route/status | Classification |
| --- | --- | --- | --- |
| company | `membership` | routed | mutating; xfail |
| company | `country` | routed | mutating; xfail |
| company | `province` | routed | mutating; xfail |
| company | `city` | routed | mutating; xfail |
| company | `listUsers` | routed | read-only |
| exam | `cancel` | routed | redirect/read-only |
| exam | `listExams` | routed | read-only |
| exam | `detailExams` | routed | read-only |
| exam | `type_exam_edit` | routed | mutating; xfail |
| exam | `guardar_captura` | routed | mutating; xfail |
| exam | `videoStream` | routed | mutating; xfail |
| exam | `streamExam` | routed | mutating; xfail |
| exam | `examsSelect` | routed | mutating; xfail |
| exam | `saveExams` | duplicate route shadowed by `ReportExam01` | not reachable as mapped |
| exam | `guardar_select_diagnostic` | no URL route | not reachable externally |

## Strict execution

Use `--runxfail` to make the desired controls fail visibly:

```bash
.venv-legacy311/bin/pytest tests/security_baseline/ --runxfail --tb=no -q
```

Executed result: **22 failed, 6 passed**. This matches the 22 expected xfails
exactly; there were no hidden or unexpected failures.
