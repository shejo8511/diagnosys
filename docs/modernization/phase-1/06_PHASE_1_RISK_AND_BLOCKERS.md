# Fase 1 — riesgos y bloqueos

## Estado global

```text
PHASE_1_STATUS = PARTIAL
```

La política PostgreSQL-only, el baseline Git, el PostgreSQL local, los datasets y el estado de migraciones quedaron identificados. La fase no puede ser PASS porque el dataset requiere reconciliación y el entorno no ejecuta `manage.py check`.

## Bloqueos

| ID | Bloqueo | Severidad | Evidencia | Condición de cierre |
|---|---|---|---|---|
| P1-B01 | PostgreSQL y SQLite tienen datos exclusivos | CRITICAL | SQLite-only: 1 user, 10 countries, 57 samples; PostgreSQL-only en múltiples dominios | Decisión funcional cifrada por delta + backup restaurado |
| P1-B02 | Dos migraciones aplicadas no tienen archivo | CRITICAL | `patient.0016_alter_examsample_diagnostic_and_more`, `patient.0017_patientexam_additional_procedures_and_more` | Recuperar/reconstruir con evidencia y ensayar grafo |
| P1-B03 | Nueve migraciones aplicadas están untracked | HIGH | PostgreSQL las registra; checkout limpio las perdería | Preservación/revisión controlada y posterior tracking autorizado |
| P1-B04 | Baseline PDF no reproducible | HIGH | xhtml2pdf/ReportLab histórico no construye en Python 3.12 | Runtime histórico o compatibilidad aprobada con golden tests |
| P1-B05 | Baseline ASGI no reproducible | HIGH | Channels/Daphne sin pins transitivos actuales reproducibles | Lock histórico o stack compatible caracterizado |
| P1-B06 | Puerto de DB divergente | HIGH | settings 5432 sin respuesta; base local en 5434 | Configuración por entorno autorizada y test sobre copia segura |
| P1-B07 | Secretos posiblemente comprometidos | CRITICAL | 3 indicadores documentados | Rotación y revisión de acceso por operador |
| P1-B08 | No existe backup restaurado | CRITICAL | No hubo destino cifrado aprobado | Backup DB/media/Git y restore rehearsal |
| P1-B09 | Patch del worktree no creado | HIGH | Diff contiene secretos/binarios clínicos | Ejecutar comando cifrado en storage aprobado |
| P1-B10 | Cero tests | HIGH | 0 test cases | Corresponde a Fase 2 después del baseline mínimo |

## Riesgos de una acción prematura

1. Ejecutar `migrate` podría consolidar un grafo que omite operaciones ya aplicadas.
2. Declarar PostgreSQL autoritativo sin reconciliar podría perder 57 muestras SQLite-only u ocultar borrados legítimos.
3. Declarar SQLite fuente principal descartaría datos PostgreSQL posteriores hasta 2026.
4. Actualizar xhtml2pdf/ReportLab para hacer arrancar el sistema podría alterar informes sin detección.
5. Cambiar settings a 5434 podría ejecutar accidentalmente tests o comandos contra datos reales.
6. Generar un lock desde el entorno parcial produciría una falsa baseline.
7. Copiar diff/media sin cifrado multiplicaría la exposición.

## Controles aplicados

- Todas las consultas DB fueron read-only.
- No se imprimieron secretos ni filas clínicas.
- SQLite no se conectó al runtime Django.
- `.venv` previo, DB, media, migraciones, source y Git history se preservaron.
- `.gitignore` ahora previene nuevos entornos, secretos, claves, caches y SQLite.
- `.env.example` solo contiene valores ficticios y no está conectado al runtime.
- No se creó `baseline.lock.txt` incompleto.

## Gate para cambiar PARTIAL a PASS

1. Crear y restaurar backups cifrados autorizados.
2. Confirmar el propósito del PostgreSQL 5434.
3. Resolver los deltas PostgreSQL/SQLite por entidad.
4. Recuperar los dos archivos de migración faltantes.
5. Conseguir un runtime legacy que importe WSGI, ASGI, URLs y PDF.
6. Obtener PASS de `manage.py check` y plan de migraciones contra una copia PostgreSQL segura.
7. Crear e instalar `requirements/baseline.lock.txt` en un segundo entorno limpio.
8. Rotar los tres secretos detectados.

Hasta entonces no es seguro actualizar Django, migrar datos, retirar SQLite o iniciar correcciones funcionales.
