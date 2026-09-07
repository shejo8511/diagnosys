# DiagnoSys frontend

Phase 8 introduces a read-only React application under `/app/`. It coexists
with the Django template UI and consumes only the versioned `/api/v1/`
contract.

## Runtime and install

Use Node 24.20.0 LTS and npm 11.19.0. With `nvm`:

```sh
nvm install
nvm use
npm ci
```

The exact dependency graph is in `package-lock.json`. Do not use the system
Node 22.14.0: it is below React Router 8's supported minimum.

## Development

Terminal 1, from the Django repository root, with the existing required
`DJANGO_SECRET_KEY` and `DB_*` environment variables configured:

```sh
.venv-phase5-verify/bin/python manage.py runserver 127.0.0.1:8000
```

Terminal 2, from `frontend/`:

```sh
npm run dev
```

Open `http://localhost:5173/app/`. Vite proxies browser requests beginning
with `/api` to `http://localhost:8000` by default, so browser credentials stay
same-origin and no CORS middleware is needed. Override only local public
development configuration when necessary:

```sh
VITE_DEV_BACKEND_URL=http://localhost:8000 npm run dev
```

`VITE_APP_BASE_PATH` may select another explicit modern prefix; the supported
Phase 8 default and documented target is `/app/`. `VITE_*` variables are
public build input and must never contain secrets.

## Verification

```sh
npm run typecheck
npm run lint
npm test
npm run build
npm audit
```

## Session and CSRF

The client uses Django's existing session cookie with `credentials:
"same-origin"`. It never writes tokens, passwords, patient data, or session
credentials to web storage. `/api/v1/auth/csrf/` supplies an ephemeral masked
token for a future mutation's `X-CSRFToken` header; Phase 8 performs no patient
mutation. An expired/absent session redirects once to the existing
`/user/signin/` page with only a validated local `/app/` return path.

## Legacy coexistence

React owns only `/app/`, `/app/patients`, and `/app/patients/:patientId` on
the Vite development origin. Django templates, forms, Bootstrap/jQuery, and
all legacy routes continue to own every non-migrated workflow. The production
bundle is not committed or deployed in Phase 8; a future same-origin reverse
proxy/static delivery decision must map `/app/` to `dist/` while retaining
`/api/`, `/user/`, `/company/`, `/patient/`, `/exam/`, and `/media/` in Django.
