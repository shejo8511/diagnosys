# Migración y reconciliación de base de datos

## Situación

- HEAD histórico usaba SQLite; el worktree cambió a PostgreSQL inline.
- PostgreSQL localhost no responde, por lo que no se sabe si representa producción.
- `db.sqlite3` está modificado y contiene datos, pero su esquema está nueve migraciones detrás del código actual.
- Recomendación: PostgreSQL soportado. **La migración/reconciliación es obligatoria si SQLite contiene datos autoritativos.**

## Principios

1. Backup antes de cualquier comando de migración.
2. Importar a una DB vacía/staging; nunca “probar” sobre producción.
3. Preservar PK, hashes de password, relaciones, timestamps y referencias.
4. Separar schema migration, data import y media migration.
5. No dual-write sin diseño formal; preferir freeze breve y cutover ensayado.
6. Validar agregados, no exponer filas clínicas.

## Fase A — Backup

**SQLite:** copia consistente con API backup o proceso detenido, checksum y permisos; copiar WAL/SHM si aplican.<br>
**PostgreSQL real:** `pg_dump` custom + roles/schema metadata + versión; además snapshot/PITR del proveedor.<br>
**Media:** manifest cifrado `source_key, size, checksum, db_reference_id, status`; contenido separado.<br>
**Git/config:** snapshot sin imprimir secretos.

Acceptance:

- restore completo en entorno aislado;
- checksums coinciden;
- credenciales de backup separadas y mínimo privilegio;
- retención/RPO/RTO aprobados.

## Fase B — Source of truth

Comparar por fuente:

| Check | SQLite | PostgreSQL candidate | Decision artifact |
|---|---|---|---|
| Django migrations | app/name | app/name | gap map |
| Tables/columns/types | schema | schema | canonical target |
| Row counts | aggregate | aggregate | count delta |
| PK ranges/sequences | min/max/count | min/max/count | sequence reset plan |
| FK violations | count | count | anomaly list cifrada |
| Clinical field presence | yes/no/null counts | same | field source |
| File references | count/checksum status | same | media manifest |
| Last update | aggregate max, sin PII | same | freshness decision |

No usar “la base con más filas” como criterio automático; el propietario funcional decide conflictos.

## Fase C — Target schema

1. Crear PostgreSQL vacío en una major soportada, último minor.
2. Aplicar migraciones desde cero con el código target de importación.
3. Confirmar extensiones estrictamente necesarias; ninguna ahora.
4. Crear constraints inicialmente según datos verificados; usar validación diferida si el volumen lo exige.
5. Mantener PK tipos compatibles y preparar sequences.
6. No agregar trigram/partitioning antes de medición.

## Fase D — Export/transform/import

Ruta preferida para este volumen:

1. Freeze de escrituras o snapshot consistente.
2. Export lógico por entidad en orden de dependencias, desde código de migración versionado.
3. Transformación determinista de encoding, timezone y paths; no transformar diagnósticos.
4. Import a staging con constraints y transacción por lote.
5. Preservar IDs y hashes de `auth_user.password`; nunca resetear passwords masivamente salvo decisión de seguridad separada.
6. Resetear sequences a `max(pk)+1`.
7. Ejecutar media migration por manifest, idempotente.
8. Repetir hasta que el rehearsal sea reproducible.

Orden:

```text
contenttypes/auth permissions
-> users/groups/permissions
-> membership/country/province/city
-> company
-> type_exam
-> patient
-> patient_exam
-> exam_sample
-> sessions only if deliberately preserved
```

No es obligatorio migrar sesiones; invalidarlas puede ser preferible tras rotar SECRET_KEY.

## Validación

### Row count

- Exact count por tabla.
- Count por tenant y por fecha en agregados, sin mostrar IDs.
- Null/non-null counts de campos nuevos.

### FK/invariants

- Toda Company tiene User/Membership/location válidos.
- Patient.company válido.
- PatientExam patient.company == exam.company.
- ExamSample patient/type/company coinciden con PatientExam.
- Unicidades confirmadas; excepciones documentadas.

### Data

- Hash agregado/checksum canónico por fila excluyendo timestamps transformados cuando aplique.
- Sampling manual por personal autorizado en ambiente seguro.
- Password login sintético/usuario de prueba, no credenciales reales en automatización.
- Timezone/date semantics y caracteres españoles.

### Files

- Referencia → objeto existente.
- Size/checksum/MIME/dimensions.
- PDF abre y contiene secciones esperadas mediante fixture sintética.
- Ningún object key contiene PII después de la migración.

### Application

- Suite characterization/security/API/E2E.
- Query plans de listados.
- Concurrencia en create patient/exam/capture.
- Backup/restore del target.

## Cutover

1. Anunciar ventana y criterios go/no-go.
2. Verificar backups y rollback deadline.
3. Poner legacy read-only/maintenance.
4. Capturar delta final.
5. Ejecutar import idempotente y media delta.
6. Validaciones automáticas; si alguna crítica falla, no abrir tráfico.
7. Deploy imagen inmutable con target DB/storage.
8. Smoke sintético y monitoreo.
9. Mantener source read-only hasta cerrar ventana.

## Rollback

- Antes de aceptar writes nuevos: volver routing/app al origen.
- Después de writes nuevos: no volver ciegamente. Detener tráfico, exportar delta, decidir forward-fix o reconciliación controlada.
- DB target se conserva para análisis; no se destruye.
- Source y media originales permanecen read-only durante retención aprobada.
- El plan detallado está en `15_ROLLBACK_PLAN.md`.

## Riesgos particulares

- Los campos actuales no existen todos en SQLite.
- Paths absolutos pueden apuntar a otra máquina.
- 672 referencias de muestra y 21 report references no se resolvieron con la heurística portable; requieren clasificación, no borrado.
- Timestamps `auto_now/auto_now_add` tienen semántica defectuosa; no “corregir” historia sin evidencia.
- `diagnostic` tiene longitudes distintas entre código y SQLite; evitar truncado.
