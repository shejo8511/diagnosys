# Phase 13B — Cache and navigation

The edit path follows the existing inline route convention:
`patients/:patientId/edit`, below the established session/company gates.
The Detail edit action links to it; confirmed success returns to Detail with
only a boolean success flag in navigation state, never a Patient payload.

Edit entry uses `fetchQuery` on the canonical detail key with staleTime zero,
retry false and AbortSignal forwarding. A one-time bootstrap snapshot separates
form base state from later cache changes. Explicit comparison uses the same key
and fresh GET. There is no focus-driven form refetch or mutation retry.

Successful PATCH installs the returned versioned resource and invalidates only
Patient lists. Unrelated caches remain untouched. Existing global session
version checks prevent stale mutation callbacks repopulating data after logout.
Authentication failure continues to clear session data once and lets SessionGate
redirect to React login; the established login offers the legacy signin path.
No second redirect mechanism was added to reconcile the prompt's legacy wording.

Installed React Router 8.3.1 exposes stable `useBlocker`. It protects Cancel,
application navigation and browser history transitions with a native modal
dialog. Escape/“Seguir editando” preserves the draft; explicit discard proceeds.
The beforeunload listener exists only for dirty/pending state and is removed on
cleanup. During a pending PATCH the dialog states that leaving cannot cancel
the server request. An unmounted form never navigates back after late success.
Confirmed success bypasses the blocker without a spurious discard prompt.

The implementation follows the installed router source and the official
[navigation blocking guidance](https://reactrouter.com/how-to/navigation-blocking).
There is no experimental prompt API, global history patch or new dependency.
