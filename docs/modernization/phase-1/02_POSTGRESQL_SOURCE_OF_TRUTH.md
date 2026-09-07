# Fase 1 — PostgreSQL source-of-truth

## Decisión no negociable

```text
DATABASE_ENGINE = POSTGRESQL_ONLY
SQLITE_RUNTIME_SUPPORTED = NO
SQLITE_FALLBACK_ALLOWED = NO
DUAL_DATABASE_SUPPORT = NO
```

Después de la migración, DiagnoSys tendrá una sola base runtime: PostgreSQL. `db.sqlite3` queda protegido únicamente como artefacto legacy de reconciliación y nunca se usará para conseguir checks o tests artificialmente verdes.

## Inventario de configuraciones

| Config location | Engine | Host classification | Port | Database name | Environment | Status |
|---|---|---|---:|---|---|---|
| Worktree `exam_core/settings.py:96-105` | PostgreSQL | LOCAL | 5432 | `diagnosysdb` | configuración actual no externalizada | No reachable; no servicio escucha en 5432 |
| `HEAD:exam_core/settings.py:95-98` | SQLite | LOCAL | N/A | `db.sqlite3` | histórico Git | Legacy only; runtime prohibido |
| Homebrew PostgreSQL 17.5 | PostgreSQL | LOCAL | 5434 | `diagnosysdb` | clúster local de desarrollo, finalidad operativa no documentada | Reachable read-only |

No se encontraron `.env`, settings alternativos, Docker, CI/CD o scripts de despliegue con otra configuración. La conexión del worktree contiene credenciales inline; no se reproducen.

## PostgreSQL detectado

- Cliente: PostgreSQL 17.5.
- Servicio Homebrew `postgresql@17`: iniciado.
- Socket/puerto configurado por el servicio: localhost 5434.
- `localhost:5432`: sin respuesta.
- `localhost:5434`: acepta conexiones.
- Base `diagnosysdb`: presente y accesible con una identidad local del sistema, no con las credenciales de aplicación verificadas.
- Esquema `public`: 19 tablas.
- Historial `django_migrations`: 72 filas.
- Migraciones propias aplicadas: 54.
- El esquema PostgreSQL presenta 0 diferencias de presencia/longitud de columnas frente a los nueve modelos actuales.

Toda inspección PostgreSQL se ejecutó con `default_transaction_read_only=on` y/o `BEGIN READ ONLY`. No hubo DDL ni escrituras.

## Datasets encontrados

| Entidad | PostgreSQL rows | SQLite rows | IDs comunes | Solo SQLite | Solo PostgreSQL |
|---|---:|---:|---:|---:|---:|
| auth_user | 8 | 5 | 4 | 1 | 4 |
| company_membership | 4 | 4 | 4 | 0 | 0 |
| company_country | 1 | 11 | 1 | 10 | 0 |
| company_province | 6 | 5 | 5 | 0 | 1 |
| company_city | 14 | 6 | 6 | 0 | 8 |
| company_company | 8 | 5 | 5 | 0 | 3 |
| exam_typeexam | 4 | 2 | 2 | 0 | 2 |
| patient_patient | 39 | 6 | 6 | 0 | 33 |
| patient_patientexam | 163 | 62 | 62 | 0 | 101 |
| patient_examsample | 4.336 | 706 | 649 | 57 | 3.687 |

Otros agregados:

| Métrica | PostgreSQL | SQLite |
|---|---:|---:|
| Sesiones | 148 | 113 |
| Muestras seleccionadas | 394 | 144 |
| Referencias de muestra no vacías | 4.336 | 706 |
| Referencias de muestra distintas | 4.295 | 680 |
| Referencias de informe no vacías | 70 | 23 |
| Última fecha de examen agregada | 2026-05-24 | 2024-04-05 |
| Última fecha de muestra agregada | 2026-05-24 | 2024-04-05 |

No se consultaron nombres, identificaciones, diagnósticos, hashes de contraseña ni valores de paths.

## Estado de SQLite

```text
SQLITE_RUNTIME_STATUS = FORBIDDEN
SQLITE_PURPOSE_AFTER_PHASE_1 = RECONCILIATION_REQUIRED
```

SQLite es más antiguo y pequeño, pero no es un subconjunto perfecto de PostgreSQL. Conserva IDs ausentes en PostgreSQL, incluidos 57 IDs de muestra. Esos deltas pueden representar borrados legítimos, datos no migrados o ramas distintas; esta fase no tiene evidencia funcional para decidir cuál.

## Decisión sobre el dataset legacy

```text
LEGACY_DATASET_STATUS = POSTGRESQL_AND_SQLITE_REQUIRE_RECONCILIATION
```

PostgreSQL es el candidato operativo principal porque es más reciente, contiene todos los campos actuales, aplica las nueve migraciones locales y tiene mayor continuidad de datos. No se declara todavía el único dataset autoritativo porque SQLite conserva registros ausentes y el historial de migraciones PostgreSQL contiene dos nodos sin archivo fuente.

Esta decisión no altera la política runtime: el resultado reconciliado debe residir exclusivamente en PostgreSQL.

## Integridad agregada PostgreSQL

- 0 discrepancias `PatientExam.company` frente a `Patient.company`.
- 0 discrepancias de company, patient o type entre `ExamSample` y `PatientExam`.
- PK con gaps esperables; no se interpretaron los gaps como pérdida por sí solos.

## Datos pendientes de reconciliar

1. 1 usuario presente solo en SQLite y 4 solo en PostgreSQL.
2. 10 países presentes solo en SQLite.
3. 57 IDs de muestras solo en SQLite y 3.687 solo en PostgreSQL.
4. Diferencias de sesiones, referencias de archivos y ventanas temporales.
5. Dos migraciones aplicadas en PostgreSQL cuyos archivos ya no están en el worktree.
6. Confirmar si el clúster local de 5434 representa desarrollo, una copia o el dataset que alimentaba la aplicación real.
7. Clasificar media referenciada por ambos datasets mediante un manifest cifrado, sin exponer nombres.

## Bloqueos

- No existe backup restaurado/verificado de PostgreSQL, SQLite y media.
- No hay acta funcional sobre borrados frente a datos pendientes de migración.
- La configuración apunta al puerto equivocado y sigue embebida en settings.
- Los secretos detectados no han sido rotados.
- El grafo de migraciones no es reproducible desde Git.

## Pasos antes de migrar datos

1. Autorizar backups cifrados y demostrar restore de PostgreSQL 5434, SQLite y media.
2. Determinar el rol del clúster 5434 con el propietario/operador.
3. Comparar los deltas por IDs usando un reporte cifrado con revisión funcional; no imprimir filas.
4. Recuperar o reconstruir con evidencia los dos archivos de migración ausentes.
5. Clasificar cada fila SQLite-only como conservar, borrado legítimo o anomalía.
6. Elegir el esquema canónico PostgreSQL y ensayar la reconciliación en una copia aislada.
7. Validar conteos, PK, FK, fechas agregadas y referencias de media.
8. Solo entonces aprobar un procedimiento de migración; esta fase no lo ejecuta.
