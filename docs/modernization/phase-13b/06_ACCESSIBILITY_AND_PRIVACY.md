# Phase 13B — Accessibility and privacy

All fields have persistent labels, native input types, length limits and
associated error text. aria-invalid/describedby identify invalid fields; loading
and saving have status regions. General errors and stale-write notices use
alerts. Focus moves to the first invalid field, general summary or conflict
heading as appropriate, then returns to the form after reconciliation.

Comparison fields use legends and descriptive radio labels; no unsafe default
choice exists. Responsive blocks inherit current tokens and allow long text to
wrap. The native navigation dialog has labeled title/description, Escape keeps
editing and explicit buttons distinguish stay/discard. jsdom tests model dialog
opening/closing only: they do not certify a real browser's modal focus trap.

No localStorage, sessionStorage, IndexedDB, query-string Patient state, clipboard
copy, unsafe HTML, analytics or Patient-value logging is introduced. The API
boundary retains same-origin credentials and existing CSRF behavior. Query keys
contain only resource IDs. Error metadata is allowlisted; technical error bodies
are not displayed as general errors. Structured validation text is escaped by
React, not interpreted as HTML.

Only synthetic fixtures are used in tests. Evidence records test names, counts,
status, source identifiers and hashes, not Patient values, request bodies,
cookies, CSRF values or secrets. Browser automation limitations and independent
review findings are recorded in the private accessibility receipt; automated
DOM tests alone are not represented as completed visual inspection.

## Visual continuity and bounded review

Comparison with the approved baseline confirms preservation of the Inter/system
font stack, light surfaces, teal actions, spacing/radius tokens, native controls,
shared shell and responsive breakpoint. Existing global rules and token values
are unchanged; new rules support required hints, reconciliation and the dialog.

The private desktop/mobile captures cover the conflict and navigation-dialog
states at 1440/390 pixels, with Patient values masked. The independent reviewer
scored all three requested fixes resolved: visible required indicators,
conditional Save guidance after reconciliation, and removal of the new eyebrow.
Its final `ship` disposition covers those fixes, not global test completion.
The separate browser receipt verifies background controls are inert, Tab does
not reach background application controls, and Escape restores focus to Cancel.
Browser chrome remains reachable through native browser keyboard behavior.

Preserve persistent labels, explicit unselected conflict choices, separate Apply
and Save actions, wrapping comparison values, and native stay/discard behavior.
Existing literal shell/badge/error colors and Create/Detail eyebrow labels were
not normalized. No PRODUCT.md, DESIGN.md or skill artifacts were added to Git.
This bounded review is not a claim of WCAG certification or all-state coverage.
