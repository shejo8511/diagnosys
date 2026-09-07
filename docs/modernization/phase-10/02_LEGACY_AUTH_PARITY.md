# Phase 10 legacy authentication parity

Evidence: `user/forms.py`, `user/views.py`, `user/urls.py`,
`user/templates/signin.html`, `user/templates/base.html` and existing
characterization tests.

| Existing behavior | Classification | React contract |
| --- | --- | --- |
| Username and password fields; Spanish sign-in action | `REQUIRED_PARITY` | semantic labeled username/password form |
| Username max 50 in legacy form | `PRESENTATION_ONLY` | API-supported max 150; password max 128 and no trimming |
| Generic invalid username/password feedback | `REQUIRED_PARITY` | one non-enumerating credential error |
| CSRF-protected session creation | `REQUIRED_PARITY` | existing public CSRF bootstrap and session POST |
| Standard Django sessions/account authentication | `REQUIRED_PARITY` | same backend is authoritative |
| POST `/user/signout/` then `/user/signin/` | `LEGACY_ONLY` | React uses CSRF-protected API DELETE then `/app/login` |
| Login `/user/signin/`, successful redirect `/user/home/` | `LEGACY_ONLY` | legacy remains available; React entry is `/app/login` |
| Already authenticated legacy login redirects home | `REQUIRED_PARITY` | authenticated React entry redirects to safe local return or `/app/` |
| Legacy does not consume `next` | `PRESENTATION_ONLY` | a new centralized, validated React-only return path |
| Bootstrap card classes, inline alert script | `PRESENTATION_ONLY` | existing React CSS tokens and accessible inline feedback |
| Remember-me/reset/MFA/registration/password-change UI | `OUT_OF_SCOPE` | not part of existing login form; no controls invented |

Legacy templates/views/routes remain available for the classic application.
There is no required auth API gap and no global rewrite of legacy navigation.
Inactive/invalid accounts retain the backend's generic authentication denial.
