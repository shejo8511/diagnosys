# Phase 8 legacy coexistence

Phase 8 adds a development/build frontend boundary; it does not deploy or
replace the current production UI.

| Owner | Paths / functions |
| --- | --- |
| React/Vite | `/app/`, `/app/patients`, `/app/patients/:patientId` |
| Django API | `/api/v1/*` |
| Django templates/forms | `/user/*`, `/company/*`, `/patient/*`, `/exam/*`, root/dashboard |
| Django protected delivery | `/media/*` |
| Django administration | `/admin/*` |
| Channels | existing ASGI/WebSocket capture transport |

React provides an explicit “Volver al sistema clásico” link. Expired sessions
return to the actual `/user/signin/` route. It does not import legacy
Bootstrap, jQuery, static JavaScript, templates, or forms. Conversely, no
legacy URL redirects to React and no existing page is removed.

The final backend suite (232), 52 characterization tests, and security gate
all pass. No Django template, form, URL, model, migration, setting, API source,
Channels consumer, or media delivery adapter was changed by Phase 8.

Development uses two terminals: existing Django `manage.py runserver` on
localhost:8000 and `npm run dev` in `frontend/`; the browser opens Vite at
localhost:5173/app/ and reaches `/api` through its same-origin proxy.

Production remains undeployed. A later reviewed deployment must serve the
hashed `dist/` assets and SPA fallback only below `/app/`, proxy `/api/` and
all legacy prefixes to Django/ASGI, use TLS, validate exact hosts/origins, and
apply CSP. Built assets are not committed in Phase 8.

`DJANGO_TEMPLATES_REMOVED = 0`

`LEGACY_FORMS_REMOVED = 0`

`LEGACY_ROUTES_PRESERVED = YES`

`LEGACY_COEXISTENCE_STATUS = PASS`
