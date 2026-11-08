# Phase 13B — Explicit three-way reconciliation

412 preserves the original base, base ETag and entire draft. It disables Save,
focuses the conflict message and performs no GET or repeated PATCH. Only the
explicit comparison button fetches the current version. Comparison failures
retain the draft and leave Save blocked; re-comparison is a manual action.

The pure helper compares each mutable field against the accepted base:

| Classification | Condition | Reconciled value |
| --- | --- | --- |
| UNCHANGED | Neither side changed | Current server |
| LOCAL_ONLY | Only draft changed | Draft |
| SERVER_ONLY | Only server changed | Current server |
| SAME_RESULT | Both changed to the same value | Shared value |
| OVERLAPPING_CONFLICT | Both changed differently | Explicit owner choice |

Each field is a vertically stacked, responsive fieldset, showing initial,
current-server and draft values. Overlaps expose two labeled native radios:
current server or local change. Neither is preselected. Applying reconciliation
remains disabled until every overlap has a choice. Non-overlapping fields use
the rules above without discarding either side's independent change.

Apply updates the base resource and draft only, clears the conflict and returns
focus to the form. A separate manual Save sends only remaining changes with
the newly accepted ETag. If no changes remain, Save stays disabled. A second
412 starts the same safe workflow with no reused choices or automatic replay.
Patient values exist only in in-memory UI state, never in receipts or URLs.
