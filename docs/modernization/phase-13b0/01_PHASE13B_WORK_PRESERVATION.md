# Phase 13B work preservation

The original 35-path manifest records path, tracked/untracked status, mode,
size and SHA-256. Its private tar backup preserves original bytes and modes;
the archive is mode 0600 inside a mode-0700 directory on FileVault storage.
No original backup or earlier receipt is overwritten.

Reverification is required before and after staging and after exact-tree
validation: 35 preserved paths, zero missing files, zero hash or mode mismatch,
and zero preserved paths in the index diff. New React files stay untracked;
the 14 tracked React modifications stay unstaged. Existing Phase 13B documents
remain byte-identical, including their historical RC-era statements.

Neither the 245-test unfinished UI suite nor repairs to its prior 22 failures
belong to this phase. The exact index uses the committed frontend baseline.
