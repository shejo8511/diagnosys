# Registro de riesgos

Escala: likelihood/impact LOW, MEDIUM, HIGH, VERY_HIGH. “Owner” es un rol sugerido, no una persona inferida.

| ID | Risk | Likelihood | Impact | Rating | Mitigation / trigger | Owner |
|---|---|---:|---:|---:|---|---|
| R-01 | Acceso cross-company/IDOR durante estado actual | HIGH | VERY_HIGH | CRITICAL | Contener endpoints, policy central, tests | Security/backend |
| R-02 | PDF/archivo clínico accesible sin autorización | HIGH | VERY_HIGH | CRITICAL | Bloqueo inmediato, private storage, audit | Security/backend |
| R-03 | Secretos versionados ya comprometidos | HIGH | VERY_HIGH | CRITICAL | Rotación y revisión de accesos; no solo borrado | Security/ops |
| R-04 | Fuente de datos equivocada en cutover | MEDIUM | VERY_HIGH | CRITICAL | Source-of-truth act, read-only comparison, rehearsals | Data owner |
| R-05 | Drift schema/migrations trunca o pierde campos | HIGH | VERY_HIGH | CRITICAL | Fresh/legacy migration tests, backup restore | Backend/data |
| R-06 | Media faltante/path absoluto impide informes | HIGH | HIGH | HIGH | Manifest checksum, classification, preserve origin | Data/storage |
| R-07 | PHI permanece en Git history/clones/backups | HIGH | HIGH | HIGH | Retention/legal plan, history rewrite coordinated later | Security/legal |
| R-08 | Reescritura pierde comportamiento oculto | HIGH | HIGH | HIGH | Option A, characterization/golden/E2E | Product/backend |
| R-09 | Permisos nuevos bloquean roles reales desconocidos | MEDIUM | HIGH | HIGH | Discover actor matrix, staged rollout/audit | Product/security |
| R-10 | Dependencias reconstruidas cambian PDF/imagen | HIGH | HIGH | HIGH | Lock baseline, golden PDF/image tests | Backend |
| R-11 | Archivo escrito sin fila o viceversa | HIGH | HIGH | HIGH | Staging/promote, idempotency, compensation | Backend/storage |
| R-12 | Carrera crea duplicados/inconsistencia | MEDIUM | HIGH | HIGH | Constraints, atomic get/create, concurrency tests | Backend/data |
| R-13 | Logs/errors/CDN exponen PHI o internals | HIGH | HIGH | HIGH | Redaction, DEBUG off, CSP/SRI, review | Security/ops |
| R-14 | Upload grande agota memoria/disco | MEDIUM | HIGH | HIGH | Proxy/app limits, validation/quota | Security/backend |
| R-15 | PostgreSQL target no dimensionado/configurado | MEDIUM | HIGH | HIGH | Load baseline, managed service, pool metrics | Ops/data |
| R-16 | Rollback después de nuevos writes pierde delta | MEDIUM | VERY_HIGH | CRITICAL | Freeze/window, backward-compatible deploy, delta plan | Incident commander |
| R-17 | WebSocket legacy tiene consumidor externo | LOW/MEDIUM | HIGH | MEDIUM | Telemetry/usage discovery before removal | Product/backend |
| R-18 | PDF síncrono degrada latencia al crecer | MEDIUM | MEDIUM | MEDIUM | Measure p95; idempotent background option | Backend/ops |
| R-19 | React/microservices prematuros retrasan seguridad | MEDIUM | HIGH | HIGH | Architecture gate; selected Option A | Architecture/product |
| R-20 | Sin owner/reglas regulatorias de retención | HIGH | HIGH | HIGH | Data classification/retention/DPA decisions | Product/legal |
| R-21 | Backups existen pero no restauran | MEDIUM | VERY_HIGH | CRITICAL | Automated restore drills and evidence | Ops/data |
| R-22 | Timestamps/audit histórico no fiable | HIGH | MEDIUM | HIGH | Preserve raw history, new append-only audit | Product/data |

## Go/no-go blockers

No-go para migración de datos o producción si cualquiera sigue abierto:

1. R-03 sin rotación/backup seguro.
2. R-04 sin fuente de verdad.
3. R-05 sin rehearsal exitoso.
4. R-01/R-02 sin regression tests.
5. R-06 sin clasificación explícita de referencias faltantes.
6. R-16/R-21 sin rollback/restore ensayados.

## Riesgo residual aceptable inicial

Puede aceptarse temporalmente frontend server-rendered, PDF síncrono y filesystem local **solo en desarrollo**. No puede aceptarse acceso cross-tenant, secretos inline, media pública o DB/media productiva sin backup.
