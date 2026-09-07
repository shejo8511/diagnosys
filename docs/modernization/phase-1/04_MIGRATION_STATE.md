# Fase 1 — estado de migraciones

## Inventario

| App | Tracked files | Untracked files | Filesystem total | SQLite applied | PostgreSQL applied |
|---|---:|---:|---:|---:|---:|
| company | 26 | 1 | 27 | 26 | 27 |
| patient | 15 | 6 | 21 | 15 | 23 |
| exam | 2 | 2 | 4 | 2 | 4 |
| Total | 43 | 9 | 52 | 43 | 54 |

PostgreSQL registra 72 migraciones incluyendo las built-in; SQLite registra 61. No se ejecutó `makemigrations`, `migrate`, `fake` ni DDL.

## Migraciones sin seguimiento

```text
company.0027_company_custom_signature_text_and_more
exam.0003_typeexam_type_exam_url
exam.0004_alter_typeexam_type_exam_url
patient.0016_alter_patient_full_name_alter_patientexam_exam_url
patient.0017_alter_examsample_diagnostic_alter_examsample_name_and_more
patient.0018_alter_examsample_url_folder_sample
patient.0019_alter_examsample_diagnostic_alter_examsample_name_and_more
patient.0020_alter_examsample_sample_url_and_more
patient.0021_patientexam_additional_procedures_and_more
```

Las nueve están aplicadas en PostgreSQL y no están aplicadas en SQLite.

## Migraciones aplicadas sin archivo

PostgreSQL registra dos nodos `patient` que no existen en el worktree:

```text
patient.0016_alter_examsample_diagnostic_and_more
patient.0017_patientexam_additional_procedures_and_more
```

Al mismo tiempo existen otros archivos actuales con números 0016 y 0017. Por tanto, el historial PostgreSQL contiene dos ramas/nombres duplicados para esos números y no puede reproducirse desde un checkout limpio.

## Análisis estático del grafo actual

- 52 archivos parseados: 0 fallos de sintaxis.
- Números duplicados dentro del filesystem actual: ninguno.
- Dependencias internas que apuntan a archivos inexistentes: ninguna.
- Archivos del filesystem no aplicados en PostgreSQL: ninguno.
- Migraciones PostgreSQL aplicadas sin archivo: 2.

El grafo actual es autoconsistente en disco, pero no representa todo el historial aplicado a PostgreSQL.

## Esquema frente a modelos

### PostgreSQL 5434

La comparación read-only de las columnas de las nueve tablas propias contra `_meta` de los modelos actuales produjo:

```text
POSTGRESQL_MODEL_SCHEMA_ISSUE_COUNT = 0
```

Esto demuestra alineación de columnas/longitudes observables, no que el historial de migraciones sea correcto ni que constraints y datos sean autoritativos.

### SQLite legacy

Se detectaron 10 diferencias:

| Tabla | Diferencia |
|---|---|
| company_company | faltan `custom_signature_text`, `enable_custom_signature` |
| exam_typeexam | falta `type_exam_url` |
| patient_examsample | longitudes distintas en `diagnostic`, `sample_url` |
| patient_patient | longitud distinta en `full_name` |
| patient_patientexam | faltan `additional_procedures`, `exam_reason`, `results`; longitud distinta en `exam_url` |

SQLite no debe recibir esas migraciones: es un artefacto legacy read-only.

## Conflictos y riesgos

1. Dos migraciones aplicadas no tienen fuente versionada.
2. Nueve migraciones críticas son archivos untracked y podrían perderse en otro checkout.
3. SQLite conserva datos ausentes de PostgreSQL pese a tener esquema antiguo.
4. Aplicar `migrate` desde el worktree a otra base no reproduciría exactamente el camino seguido por PostgreSQL.
5. Renombrar, fingir o fusionar migraciones sin recuperar el contenido histórico podría ocultar operaciones o pérdida de datos.

## Estado

```text
TRACKED_MIGRATIONS = 43
UNTRACKED_MIGRATIONS = 9
MISSING_MIGRATIONS = 2 APPLIED-IN-POSTGRESQL FILES
DUPLICATE_NUMBERS = patient 0016 and 0017 in PostgreSQL history
DEPENDENCY_PROBLEMS = NONE IN CURRENT FILESYSTEM; HISTORY DIVERGENCE PRESENT
MIGRATION_STATUS = BLOCKED_PENDING_RECONCILIATION
```

## Reconciliación requerida

1. Buscar los dos archivos ausentes en otros clones, branches, backups o artefactos de deploy.
2. Calcular y revisar sus operaciones sin ejecutar nada.
3. Comparar constraints, defaults e índices PostgreSQL con el estado proyectado del grafo.
4. Conservar las nueve migraciones locales como evidencia; no regenerarlas.
5. Diseñar un grafo canónico que reconozca la historia aplicada, probado primero en una copia PostgreSQL aislada.
6. Validar una instalación fresh y una actualización desde snapshot antes de cualquier merge/fake.
