# Plan de rollback

## Objetivo

Volver a un servicio seguro y consistente sin perder writes ni ocultar corrupción. “Redeploy versión anterior” no basta si hubo migrations, import o movimientos de media.

## Preparación obligatoria

- Owner/incident commander y canales definidos.
- Build anterior y nuevo identificados por digest.
- Backups DB restaurados en rehearsal, no solo creados.
- Media origen preservada read-only y manifest checksum.
- Migrations clasificadas expand/backfill/switch/contract.
- Ventana, RPO/RTO y punto de no retorno aprobados.
- Scripts idempotentes y logs sin PHI.

## Niveles

### L1 — Code only

Aplica si no cambió schema/data/storage.

1. Quitar tráfico del release nuevo.
2. Activar imagen anterior/feature flag legacy.
3. Smoke y health.
4. Conservar release fallido/logs para análisis.

### L2 — Backward-compatible schema

Aplica tras `expand`, antes de contract/drop.

1. Desplegar código anterior compatible con columnas nuevas.
2. No revertir columnas aditivas durante incidente.
3. Detener backfill si causa daño; conservar checkpoint.
4. Validar datos y replanificar forward fix.

### L3 — Data import/cutover sin nuevos writes

1. Mantener maintenance/read-only.
2. Redirigir a source original.
3. Marcar target fallido read-only; no borrarlo.
4. Comparar fallos y repetir rehearsal.

### L4 — Data cutover con nuevos writes

Es el caso peligroso.

1. Detener writes inmediatamente; capturar timestamp/request range.
2. Snapshot target y source.
3. Extraer delta nuevo con IDs/audit/checksums.
4. Elegir forward-fix preferido o reconciliación target→source aprobada.
5. Nunca restaurar backup antiguo sobre nuevos writes sin delta.
6. Reabrir solo después de FK/count/application checks.

### L5 — Media/storage

1. Cambiar adapter/read routing al origen solo si DB keys conservan mapping.
2. No borrar target ni origen.
3. Para nuevos uploads, detener captura o copiar delta por manifest.
4. Validar checksums y permisos; evitar signed URLs antiguas.

## Trigger table

| Trigger | Automatic action | Decision |
|---|---|---|
| Health/readiness fails | stop rollout | L1/L2 |
| Auth/cross-tenant regression | remove traffic immediately | rollback code; never disable policy |
| Row/FK/checksum mismatch | no-go, keep maintenance | L3 |
| Error/latency spike | pause rollout | inspect, L1 if threshold reached |
| Missing media above approved manifest | no-go | L5/source mapping |
| Migration lock/timeout | abort job safely | restore only if partial non-transactional change |
| New write divergence | stop writes | L4 |

## Validation after rollback

- login/session and permissions;
- counts/FK/invariants and newest expected write;
- sample upload and authorized access;
- report generation/download;
- audit/log continuity;
- health/metrics/error rate;
- no old secret reactivated.

## Data recovery artifacts

| Artifact | Retention during migration |
|---|---|
| Git/source snapshot | Immutable |
| DB source | Read-only until rollback window closes |
| DB target snapshots | Before import, before cutover, incident |
| Media source | Read-only/versioned |
| Media mapping | Source key, target key, checksum, status |
| Import/backfill logs | Counts/checkpoints, encrypted/redacted |
| Build images/SBOM | Previous + current |

## Roll-forward preference

Cuando el schema es backward-compatible y hay nuevos writes, corregir hacia delante suele ser más seguro que revertir datos. El incident commander decide usando evidencia, no presión de tiempo. Contract/drop migrations solo se ejecutan tras cerrar formalmente la ventana de rollback.
