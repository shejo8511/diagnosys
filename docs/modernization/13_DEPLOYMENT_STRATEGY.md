# Estrategia de despliegue y CI/CD

## Estado actual

Solo se declara `gunicorn`. No hay Dockerfile, compose, Procfile, nginx, Makefile, CI, health checks, env example, lock confiable ni documentación. ASGI importa Channels ausente; WSGI termina importando views con dependencias también ausentes.

## Topología objetivo inicial

```mermaid
flowchart LR
    U[HTTPS client] --> LB[Managed LB / reverse proxy]
    LB --> APP[Django immutable container]
    APP --> PG[(Managed PostgreSQL)]
    APP --> OS[(Private object storage)]
    APP --> ERR[Error tracking]
    APP --> LOG[Central logs/metrics]
```

- Un servicio Django con réplicas stateless solo cuando sea necesario.
- WSGI es suficiente si se retira WebSocket legacy; elegir ASGI solo si queda una necesidad async real.
- Static assets servidos por CDN/proxy desde build, no por Django en producción.
- Media privada en object storage, no volumen local compartido.
- PostgreSQL gestionado con backups/PITR.
- Sin worker/queue inicial.

## Container futuro

- Base Python 3.13.15 slim con digest fijado y usuario no root.
- Multi-stage build; compilers fuera de runtime.
- Lock con hashes/SBOM; dependencias directas mínimas.
- `collectstatic` en build/release según estrategia.
- No copiar `.git`, `.env`, SQLite, media, tests sensibles, `.venv`, pyc.
- Read-only root filesystem; tmp explícito con límites.
- Health endpoints sin versión/config/secrets detallados.

## Settings y secretos

| Environment | DB/storage | DEBUG | Secrets |
|---|---|---:|---|
| local | disposable PostgreSQL + local temp storage | true | dev-only generated |
| test/CI | ephemeral PostgreSQL/storage fake | false where relevant | ephemeral |
| staging | managed-equivalent, synthetic data | false | secret manager |
| production | managed PG + private object storage | false | secret manager/KMS |

Settings validate required env at startup. No fallback production secret ni password por defecto. Documentar `SECURE_PROXY_SSL_HEADER` solo si el proxy controla el header.

## Pipeline de pull request

### Backend

1. Secret scan y policy de archivos prohibidos.
2. Lock/install reproducible + SBOM.
3. Ruff (lint/format check) y type check incremental.
4. `manage.py check` y `check --deploy` con settings de prueba productiva.
5. `makemigrations --check --dry-run`; migration lint.
6. pytest unit/integration sobre PostgreSQL.
7. Permission matrix y API contract.
8. `pip-audit`/SAST/licensing policy.

### Frontend

1. ESLint/format.
2. TypeScript `tsc --noEmit`.
3. Vitest/Testing Library.
4. Production asset build.
5. Dependency audit con política definida.

### E2E

- Playwright sobre artefacto desplegado en entorno efímero/staging.
- Cámara/media sintéticas y no datos reales.
- Authorization/cross-tenant smoke siempre.

## Release/deploy

1. Build una vez, firmar y almacenar imagen/SBOM.
2. Deploy a staging con migración sobre copia.
3. Backup/restore gate y migration rehearsal.
4. Aprobación manual para producción mientras el riesgo sea HIGH.
5. Migrations como release job único, con locks/timeouts.
6. Rolling o blue/green solo si migrations son backward-compatible.
7. Smoke `/health/*`, login sintético, exam list y storage.
8. Monitoreo intensivo durante ventana; cerrar formalmente rollback.

No ejecutar migrations destructivas al arrancar cada réplica.

## Migration compatibility pattern

```text
Release N: expand schema (nullable/new table), code writes compatible
Backfill: resumable/idempotent command
Release N+1: switch reads/writes
Verify: data and old code no longer depend on old field
Release N+2: contract/drop in separate approved migration
```

## Observability/SLO baseline

- Request rate/error/latency por route template, no path con ID.
- DB query count/slow queries/pool saturation.
- Upload count/bytes/rejections, storage latency/errors.
- PDF generation duration/failure.
- Auth failures/access denials con thresholds, sin username/PHI en métricas.
- Backup age/restore test result.

SLOs se fijan después de baseline; no inventar números en esta auditoría.

## Health

### `/health/live`

- 200 si proceso puede responder.
- Sin query DB ni detalle de dependencias.
- Body mínimo `{status:"ok"}`.

### `/health/ready`

- Comprueba DB y storage esencial con timeout corto.
- 200 ready / 503 unavailable.
- No muestra host, credencial, SQL, bucket ni excepción.
- Acceso externo limitado según plataforma.

## Backup/DR

- PostgreSQL PITR + backup lógico periódico; restore drill.
- Object versioning/retention compatible con política clínica.
- Backups cifrados y access logged.
- Runbook de pérdida DB, pérdida object, corrupción lógica y credencial comprometida.
- Definir RPO/RTO con negocio/regulación; no se puede inferir del código.

## No incorporar ahora

- Kubernetes, service mesh, multi-region activo-activo, queue cluster, Redis cache o microservicios.
- Se revisan cuando carga, availability target y equipo operativo lo requieran.
