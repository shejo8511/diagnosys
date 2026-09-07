# Static asset deployment

| Surface | Producer | Deployment destination | Serving owner | Cache / authorization |
| --- | --- | --- | --- | --- |
| React HTML | `npm ci` then `npm run build` in frontend | `/srv/diagnosys/frontend/app/index.html` | Nginx `/app/` | no-cache, strict route-scoped CSP |
| Hashed React JS/CSS | Same release build | `/srv/diagnosys/frontend/app/assets/` | Nginx `/app/assets/` | immutable one year; missing file 404, never SPA HTML |
| Django/admin assets | Production `collectstatic --noinput` | `/srv/diagnosys/static/` | Nginx `/static/` | Public assets only |
| Legacy app static | Django finders + root `static/` in STATICFILES_DIRS | Same collected static tree | Nginx | Preserves sounds, images, favicon, app assets |
| Clinical image/PDF | Existing services, no build step | Persistent PRIVATE `BASE_DIR/media` mount | Authenticated domain API / approved legacy view only | Never copy to public roots; tenant authorization remains mandatory |

Frontend base must be `/app/`. Direct refresh requests for `/app/`, `/app/login`,
`/app/patients`, `/app/patients/new`, `/app/patients/1`, `/app/exams` and
`/app/exams/1` all resolve to the same built index. Django templates do not
render React pages. React route/login guards still run in the browser.

Deploy the entire reviewed build as an immutable release artifact and switch
HTML/assets together. Retain old referenced hashed assets for in-flight clients
when implementing the external release switch; never cache HTML as immutable.
Build with the recorded lock and Node 24.20.0/npm 11.19.0. No external CDN or
production API hostname is injected into this same-origin deployment.

`frontend/dist/`, `frontend/node_modules/`, `frontend/coverage/` remain ignored;
build output is not added to Git. Artifact hashes belong to a release registry,
not committed build directories. The local clean build preserved the prior
JS/CSS filenames and sizes; no new React business slice was introduced.

Local evidence: real built files served by pinned Nginx, seven refresh paths,
asset MIME/cache/CSP checks, missing asset rejection, synthetic collected static
probe, and `collectstatic` in a disposable test directory preserving legacy and
admin assets. No real media directory is mounted in the Nginx fixture.

Strict CSP remains scoped to React. Required legacy inline/CDN behavior is not
silently broken by imposing it globally; legacy CSP migration is separate work.
