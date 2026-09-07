# Plan de migración incremental

## Estrategia

**Opción A, strangler interno y cero big-bang.** Se mantiene el deploy Django, se encapsula un caso de uso y se sustituye su ruta legacy solo tras paridad. Ninguna fase elimina datos/media o retira funcionalidad antes de cumplir:

- FUNCTIONAL PARITY;
- TEST COVERAGE;
- DATA VALIDATION;
- SECURITY VALIDATION;
- ROLLBACK REHEARSAL.

```mermaid
flowchart LR
    R[Legacy URL/view] --> C{Feature route}
    C -->|legacy| L[Legacy implementation]
    C -->|migrated cohort| N[New use case/module]
    L --> D[(Same reconciled data)]
    N --> D
    L --> S[Storage adapter]
    N --> S
```

## Milestone 0 — Freeze and preserve evidence

- **OBJECTIVE:** crear una baseline recuperable sin perder los cambios existentes.
- **FUNCTIONAL_SCOPE:** ninguno.
- **TECHNICAL_SCOPE:** branch/commit autorizado, backup Git bundle, SQLite/media/settings inventariados; secrets excluidos de outputs.
- **DEPENDENCIES:** propietario del repositorio y ubicación segura cifrada.
- **FILES:** todo el snapshot; no reformat.
- **TESTS:** hashes/checksums de backup, restore en directorio aislado.
- **RISK:** accidentalmente confirmar secretos/PHI; **HIGH**.
- **ACCEPTANCE_CRITERIA:** snapshot restaurado idéntico y lista de cambios aprobada.
- **ROLLBACK:** restaurar bundle/backup; el workspace original permanece intacto.
- **COMPLEXITY:** MEDIUM.

## Milestone 1 — Establish authoritative data source

- **OBJECTIVE:** decidir si SQLite, PostgreSQL remoto o una combinación es fuente de verdad.
- **FUNCTIONAL_SCOPE:** usuarios, empresas, pacientes, exámenes, muestras, informes.
- **TECHNICAL_SCOPE:** dumps read-only, schema/migration tables, row counts, FK checks, file manifest con hashes y rutas redactadas.
- **DEPENDENCIES:** acceso productivo autorizado; M0.
- **FILES:** manifest de migración cifrado; documentación sin PHI.
- **TESTS:** comparar counts/PK/FK/timestamps/file refs entre fuentes.
- **RISK:** sobrescribir la fuente correcta o copiar datos incompletos; **VERY_HIGH**.
- **ACCEPTANCE_CRITERIA:** acta firmada de source of truth y gaps por entidad/archivo.
- **ROLLBACK:** read-only; no hay cambio que revertir.
- **COMPLEXITY:** HIGH.

## Milestone 2 — Rotate and contain secrets/access

- **OBJECTIVE:** contener exposiciones sin esperar la modernización completa.
- **FUNCTIONAL_SCOPE:** sesión, DB, certificados, repositorio.
- **TECHNICAL_SCOPE:** rotación SECRET_KEY/DB/cert, secret store, revisar accesos; retirar tracking futuro de DB/media sin reescribir historia aún.
- **DEPENDENCIES:** M0/M1, operador de infraestructura.
- **FILES:** settings por entorno, templates de env sin valores.
- **TESTS:** login, sesiones nuevas, DB connectivity, certificate smoke test, secret scan.
- **RISK:** invalidar sesiones o despliegue; **HIGH**.
- **ACCEPTANCE_CRITERIA:** secretos viejos revocados y ninguno en HEAD/build/log.
- **ROLLBACK:** fallback keys temporalmente controladas y credencial anterior solo durante ventana; revocar al cerrar.
- **COMPLEXITY:** MEDIUM.

## Milestone 3 — Reconstruct reproducible baseline

- **OBJECTIVE:** arrancar exactamente el comportamiento real antes de actualizar.
- **FUNCTIONAL_SCOPE:** todos los imports/URLs.
- **TECHNICAL_SCOPE:** dependencias directas mínimas, lock con hashes, Python/runtime real, settings dev/test sin producción.
- **DEPENDENCIES:** M0/M1.
- **FILES:** requirements/pyproject/lock, env example, README; sin upgrade funcional.
- **TESTS:** import all, `manage.py check`, migration plan read-only, smoke HTTP.
- **RISK:** elegir 4.2 vs 5.1 equivocado; **HIGH**.
- **ACCEPTANCE_CRITERIA:** build limpio reproducible dos veces y misma baseline funcional.
- **ROLLBACK:** imagen/lock anterior y snapshot M0.
- **COMPLEXITY:** HIGH.

## Milestone 4 — Characterization and security tests

- **OBJECTIVE:** fijar comportamiento y demostrar vulnerabilidades antes de cambiarlas.
- **FUNCTIONAL_SCOPE:** auth, tenant, paciente, captura, diagnóstico, PDF, catálogos.
- **TECHNICAL_SCOPE:** pytest/pytest-django, fixtures sintéticas, storage temporal, golden PDF semantic/visual.
- **DEPENDENCIES:** M3.
- **FILES:** tests únicamente al principio.
- **TESTS:** matriz completa de `12_TEST_STRATEGY.md`.
- **RISK:** tests que codifiquen vulnerabilidades como deseadas; **MEDIUM**.
- **ACCEPTANCE_CRITERIA:** flujos críticos cubiertos y security tests fallan por la razón esperada antes del fix.
- **ROLLBACK:** retirar solo tests nuevos; no datos productivos.
- **COMPLEXITY:** HIGH.

## Milestone 5 — Emergency authorization hardening

- **OBJECTIVE:** cerrar IDOR, PDF público, CSRF y logging PHI.
- **FUNCTIONAL_SCOPE:** empresa/password, examen/muestras/reportes, catálogos.
- **TECHNICAL_SCOPE:** access policy común, scoped querysets, permisos por rol, login/logout seguro, errors opacos.
- **DEPENDENCIES:** M4.
- **FILES:** views/policies/tests/settings.
- **TESTS:** anonymous/cross-user/cross-company/CSRF/rate-limit.
- **RISK:** bloquear usuarios legítimos no modelados; **HIGH**.
- **ACCEPTANCE_CRITERIA:** ningún ID directo cruza tenant; rutas admin verifican permiso en servidor.
- **ROLLBACK:** feature flag de policy por ruta solo durante despliegue; nunca reabrir PDF público.
- **COMPLEXITY:** HIGH.

## Milestone 6 — Reconcile schema and domain invariants

- **OBJECTIVE:** alinear models, migrations y base autoritativa.
- **FUNCTIONAL_SCOPE:** todos los modelos y campos clínicos actuales.
- **TECHNICAL_SCOPE:** migraciones faltantes validadas, constraints, timestamps y data backfills separados.
- **DEPENDENCIES:** M1/M4/M5.
- **FILES:** models/migrations/tests; manifests.
- **TESTS:** `makemigrations --check`, migrate fresh, migrate copy, rollback rehearsal cuando sea reversible, integrity queries.
- **RISK:** truncado/constraint inválido; **VERY_HIGH**.
- **ACCEPTANCE_CRITERIA:** esquema esperado, counts/PK/FK y valores agregados equivalentes.
- **ROLLBACK:** restore DB completo; no confiar en reverse migration para cambios de datos.
- **COMPLEXITY:** VERY_HIGH.

## Milestone 7 — PostgreSQL migration/reconciliation

- **OBJECTIVE:** ejecutar sobre PostgreSQL soportado sin pérdida.
- **FUNCTIONAL_SCOPE:** toda persistencia transaccional.
- **TECHNICAL_SCOPE:** procedimiento de `10_DATABASE_MIGRATION.md`, rehearsals, connection pooling medido.
- **DEPENDENCIES:** M6 y backup probado.
- **FILES:** config/env/deploy/migration tooling.
- **TESTS:** row/FK/sequence/hash/application parity y concurrent writes.
- **RISK:** pérdida/downtime/dual write; **VERY_HIGH**.
- **ACCEPTANCE_CRITERIA:** dos rehearsals exitosos y ventana/cutover aprobados.
- **ROLLBACK:** detener writes, volver a snapshot/source dentro de RPO; no dual-write improvisado.
- **COMPLEXITY:** VERY_HIGH.

## Milestone 8 — Private storage and media reconciliation

- **OBJECTIVE:** sacar paths/PII del dominio y proteger media.
- **FUNCTIONAL_SCOPE:** logos, muestras y PDFs.
- **TECHNICAL_SCOPE:** StoragePort, keys opacas, manifest source→target, checksums, authorized downloads.
- **DEPENDENCIES:** M1/M5; puede correr paralelo a M7 después del manifest.
- **FILES:** storage adapter, models metadata, commands, tests.
- **TESTS:** MIME/size/dimensions, cross-tenant, missing file, idempotent copy, checksum.
- **RISK:** referencias rotas y exposición; **VERY_HIGH**.
- **ACCEPTANCE_CRITERIA:** 100% de referencias clasificadas como migrated/missing-approved; acceso privado.
- **ROLLBACK:** conservar origen read-only y mapping; cambiar adapter al origen durante ventana.
- **COMPLEXITY:** VERY_HIGH.

## Milestone 9 — Modularize core use cases

- **OBJECTIVE:** mover reglas fuera de views sin cambiar comportamiento.
- **FUNCTIONAL_SCOPE:** start exam, capture sample, interpret exam, generate report.
- **TECHNICAL_SCOPE:** commands/results, transaction boundaries, policies, audit events; no repository genérico.
- **DEPENDENCIES:** M4/M5; DB/storage abstractions listas.
- **FILES:** módulos de dominio/application + adapters legacy.
- **TESTS:** characterization + unit services + integration DB/storage.
- **RISK:** doble implementación divergente; **HIGH**.
- **ACCEPTANCE_CRITERIA:** rutas legacy llaman servicios nuevos y golden outputs pasan.
- **ROLLBACK:** route flag al adapter legacy mientras ambas rutas usan los mismos datos.
- **COMPLEXITY:** HIGH.

## Milestone 10 — API v1 and same-origin frontend modernization

- **OBJECTIVE:** exponer casos de uso a TS y móvil futuro sin model CRUD.
- **FUNCTIONAL_SCOPE:** session/me, lookup paciente, exam workflow, sample upload, interpretation/report/list.
- **TECHNICAL_SCOPE:** DRF serializers, permissions, OpenAPI, error schema; templates + TS capture module.
- **DEPENDENCIES:** M9.
- **FILES:** api/v1, static frontend modules, schema/tests.
- **TESTS:** contract, CSRF/session, upload, accessibility, Vitest/Playwright.
- **RISK:** paridad UI/cámara; **HIGH**.
- **ACCEPTANCE_CRITERIA:** OpenAPI validada; flujo E2E en navegadores soportados y fallback legacy.
- **ROLLBACK:** flag por pantalla/endpoint; no eliminar template legacy.
- **COMPLEXITY:** HIGH.

## Milestone 11 — Upgrade runtime/framework

- **OBJECTIVE:** llegar a Python 3.13.15/Django 5.2.17 LTS/DRF 3.16.x.
- **FUNCTIONAL_SCOPE:** sin cambio intencional.
- **TECHNICAL_SCOPE:** escalones 4.2→5.0→5.1→5.2 o 5.1→5.2 según runtime real; reemplazar pytz gradualmente.
- **DEPENDENCIES:** M3/M4 y compatibilidad de PDF/Pillow/storage.
- **FILES:** runtime/dependencies/deprecations.
- **TESTS:** suite completa por escalón, warnings como errors seleccionados, checks deploy.
- **RISK:** breaking changes de dependencias/HTML/PDF; **HIGH**.
- **ACCEPTANCE_CRITERIA:** cero deprecation bloqueante, suite/E2E/golden y staging estable.
- **ROLLBACK:** imagen y DB compatible anterior; migraciones desacopladas del deploy de runtime.
- **COMPLEXITY:** HIGH.

## Milestone 12 — CI/CD, observability and hardened deployment

- **OBJECTIVE:** hacer cada release verificable y operable.
- **FUNCTIONAL_SCOPE:** todos.
- **TECHNICAL_SCOPE:** Docker multi-stage, CI gates, health, structured logs, error tracking, metrics, backups.
- **DEPENDENCIES:** M10/M11.
- **FILES:** Docker/CI/deploy/config.
- **TESTS:** build, SAST/deps, migration check, restore test, smoke/ready/live.
- **RISK:** config/proxy/secret errors; **HIGH**.
- **ACCEPTANCE_CRITERIA:** artefacto inmutable promovido a staging y production; rollback probado.
- **ROLLBACK:** redeploy imagen anterior + restore solo si schema/data lo exige.
- **COMPLEXITY:** HIGH.

## Milestone 13 — Cutover and legacy retirement

- **OBJECTIVE:** activar arquitectura nueva por cohort/ruta y retirar solo código probado muerto.
- **FUNCTIONAL_SCOPE:** gradual por módulos.
- **TECHNICAL_SCOPE:** feature flags, monitoring, reconciliation post-cutover, decommission plan.
- **DEPENDENCIES:** M0-M12.
- **FILES:** flags/runbooks; eliminaciones en PRs separados.
- **TESTS:** production smoke sintético, metrics comparison, audit sampling.
- **RISK:** regresión no detectada; **HIGH**.
- **ACCEPTANCE_CRITERIA:** ventana estable, parity/security/data signed off, rollback window cerrada formalmente.
- **ROLLBACK:** flags → versión anterior → DB/storage plan de `15_ROLLBACK_PLAN.md`.
- **COMPLEXITY:** HIGH.

## Orden de migración funcional

1. Seguridad de identidad/tenant.
2. Listado/lookup read-only scoped.
3. Inicio/reanudación de examen.
4. Captura y storage.
5. Selección/interpretación.
6. Reporte/descarga.
7. Catálogos y administración.
8. API/TS.
9. Retirada Celery/Channels/código muerto confirmados.

## Gates no negociables

- No migrar DB sin source of truth y backup restaurado.
- No cambiar paths de media sin manifest/checksum/rollback.
- No retirar URL legacy sin E2E/golden y observabilidad.
- No habilitar móvil/terceros con el login DRF actual.
- No reescribir historia Git mientras exista incertidumbre sobre copias/colaboradores y requisitos de retención.
