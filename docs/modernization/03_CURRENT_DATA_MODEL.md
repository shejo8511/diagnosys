# Modelo de datos actual

## Alcance y fuentes

- Código actual de `company/models.py`, `patient/models.py` y `exam/models.py`.
- 52 archivos de migración.
- SQLite abierto en modo read-only: esquema, índices, conteos y validaciones agregadas.
- No se consultaron nombres, identificaciones, diagnósticos ni contenido de archivos.
- La configuración apunta ahora a PostgreSQL, pero el servicio local no está disponible; su esquema/datos no pudieron verificarse.

## ER actual

```mermaid
erDiagram
    AUTH_USER ||--o| COMPANY : owns
    AUTH_USER ||--o{ MEMBERSHIP : audits
    AUTH_USER ||--o{ COUNTRY : audits
    AUTH_USER ||--o{ PROVINCE : audits
    AUTH_USER ||--o{ CITY : audits
    AUTH_USER ||--o{ TYPE_EXAM : audits
    AUTH_USER ||--o{ PATIENT : audits
    AUTH_USER ||--o{ PATIENT_EXAM : audits
    AUTH_USER ||--o{ EXAM_SAMPLE : audits
    MEMBERSHIP ||--o{ COMPANY : plan
    COUNTRY ||--o{ PROVINCE : contains
    COUNTRY ||--o{ CITY : duplicates_scope
    PROVINCE ||--o{ CITY : contains
    COUNTRY ||--o{ COMPANY : located
    PROVINCE ||--o{ COMPANY : located
    CITY ||--o{ COMPANY : located
    COMPANY ||--o{ PATIENT : owns
    PATIENT ||--o{ PATIENT_EXAM : receives
    COMPANY ||--o{ PATIENT_EXAM : scopes
    TYPE_EXAM ||--o{ PATIENT_EXAM : categorizes
    PATIENT_EXAM ||--o{ EXAM_SAMPLE : has
    PATIENT ||--o{ EXAM_SAMPLE : redundant_patient
    COMPANY ||--o{ EXAM_SAMPLE : redundant_company
    TYPE_EXAM ||--o{ EXAM_SAMPLE : redundant_type
```

## Convenciones comunes

- PK implícita `BigAutoField` en el estado de modelos; SQLite conserva `INTEGER` PK en varias tablas por su historia.
- Todas las relaciones de dominio usan `on_delete=PROTECT`; no hay cascadas destructivas.
- `create_by`/`update_by` son FK nullable a User y usan related names específicos.
- `enabled=True` es un soft-delete incompleto: no hay `deleted_at`, actor, motivo ni manager que lo aplique por defecto.
- Los timestamps no son fiables como auditoría. En varios modelos `date_creation=auto_now` cambia en cada save y `date_updated=auto_now_add` solo se fija al crear, semántica invertida. En Patient/PatientExam/ExamSample ambos usan `auto_now`.

## Tablas y campos

### Membership

| Campo | Tipo/constraint | Observación |
|---|---|---|
| id | PK | Implícita |
| name | varchar(50), unique | Nombre global |
| description | text(10000) | Requerido |
| cost | decimal(7,2) | Form usa max_digits 10, divergencia |
| connections | int nullable/blank | Sin enforcement observado |
| create_by/update_by | FK User, nullable, PROTECT | Auditoría parcial |
| date_creation/date_updated | datetime nullable | Semántica invertida |
| enabled | bool default true | Estado lógico |

### Country / Province / City

- Country: `name` unique global; audit y enabled.
- Province: `name`, FK Country; unique `(country, name)`.
- City: `name`, FK Country y Province; unique `(country, province, name)`.
- No constraint garantiza que `City.country == City.province.country`.

### Company

| Campo | Tipo/constraint | Sensibilidad |
|---|---|---|
| company_name | varchar(50) | Comercial |
| name, last_name | varchar(50) | PII |
| identification/type | varchar(13/10) | PII/identificador |
| phone, address | varchar(10/500) | PII |
| registration/pay/court dates | datetime | Comercial |
| logo | ImageField `logos/`, nullable | Archivo |
| country/province/city | FK PROTECT | Ubicación |
| membership | FK PROTECT | Plan |
| user | OneToOne User, PROTECT | Único constraint relacional fuerte |
| enable_custom_signature | bool | Solo código/migración 0027 no aplicada en SQLite |
| custom_signature_text | varchar(255), nullable | Puede contener identidad profesional |
| audit/enabled | comunes | Auditoría incompleta |

No hay unique explícito para identificación ni company_name, aunque el registro comprueba identificación en Python.

### TypeExam

- `name varchar(50) unique`.
- `description text(10000)`.
- `type_exam_url ImageField(upload_to=logos/, nullable)` en código actual; no existe en el SQLite auditado.
- Audit/enabled comunes.
- Reglas clínicas dependen del valor literal de `name`; cambiarlo puede cambiar comportamiento.

### Patient

| Campo | Tipo | Sensibilidad/consistencia |
|---|---|---|
| full_name | varchar(1000) actual | PHI/PII; SQLite conserva varchar(100) |
| identification | varchar(10) | PII; no unique compuesto |
| company | FK Company PROTECT | Tenant |
| birthday | date nullable | PHI |
| age | int nullable | Derivado y queda obsoleto |
| audit/enabled | comunes | Sensible |

Falta constraint unique `(company, identification)` e índice alineado con lookup. El código hace check previo, susceptible a carrera.

### PatientExam

| Campo | Tipo | Sensibilidad/consistencia |
|---|---|---|
| patient | FK Patient PROTECT | PHI |
| type_exam | FK TypeExam PROTECT | Clínico |
| company | FK Company PROTECT | Tenant redundante |
| date_exam | date nullable | Clínico |
| exam_url | varchar(10000) nullable | Referencia manual a PDF; SQLite varchar(5000) |
| diagnostic_general | varchar(2500) nullable/default empty | PHI |
| exam_reason | varchar(2500) nullable/default empty | PHI; ausente en SQLite |
| results | varchar(2500) nullable/default empty | PHI; ausente en SQLite |
| additional_procedures | varchar(2500) nullable/default empty | PHI; ausente en SQLite |
| audit/enabled | comunes | Auditoría incompleta |

Faltan:

- unique/constraint para `(patient, type_exam, company, date_exam)` si esa es la regla confirmada;
- constraint que garantice `patient.company == company`;
- estado explícito (`draft`, `capturing`, `interpreted`, `reported`, etc.);
- versionado o historial de cambios clínicos.

### ExamSample

| Campo | Tipo | Sensibilidad/consistencia |
|---|---|---|
| name | varchar(1000) | Incluye identificadores en el patrón actual |
| patient/type_exam/company | FK PROTECT | Redundantes con PatientExam |
| patientexam | FK PatientExam PROTECT | Agregado principal |
| url_folder_sample | varchar(5000) | Ruta manual no portable |
| sample_url | ImageField max_length 255 nullable | Archivo médico; SQLite varchar(100) |
| save_date | date nullable | Clínico |
| select | bool default false | Selección para informe |
| diagnostic | varchar(1000) actual | PHI; SQLite conserva varchar(2500) |
| audit/enabled | comunes | Auditoría incompleta |

No hay constraints que aseguren que las cuatro referencias pertenecen al mismo agregado. El SQLite actual no contiene inconsistencias en esas relaciones, pero la aplicación permite crearlas.

## Índices

SQLite tiene índices automáticos para cada FK y unique constraints de Membership/Country/Province/City/TypeExam/Company.user. Faltan índices/constraints compuestos para:

1. Patient `(company_id, identification)`; probablemente unique.
2. PatientExam `(company_id, date_creation/date_exam desc)` para listados.
3. PatientExam `(patient_id, type_exam_id, company_id, date_exam)`; probablemente unique.
4. ExamSample `(patientexam_id, select)` para PDF.
5. Búsqueda por nombre/identificación con `icontains`; en PostgreSQL evaluar trigram solo cuando el volumen lo justifique.

No se deben agregar índices antes de confirmar queries y regla de unicidad mediante characterization tests.

## Conteos agregados del SQLite

| Tabla | Filas |
|---|---:|
| auth_user | 5 |
| auth_group | 0 |
| auth_permission | 64 |
| auth_user_groups | 0 |
| auth_user_user_permissions | 0 |
| company_membership | 4 |
| company_country | 11 |
| company_province | 5 |
| company_city | 6 |
| company_company | 5 |
| exam_typeexam | 2 |
| patient_patient | 6 |
| patient_patientexam | 62 |
| patient_examsample | 706 |
| django_session | 113 |
| django_migrations | 61 |

## Integridad agregada

| Comprobación | Resultado |
|---|---:|
| `PRAGMA quick_check` | ok |
| Violaciones FK | 0 |
| Duplicados `(company, patient identification)` | 0 grupos |
| Duplicados regla de examen diario | 0 grupos |
| PatientExam.company distinto de Patient.company | 0 |
| Sample.company/patient/type distinto de su PatientExam | 0/0/0 |
| Muestras seleccionadas | 144 |
| Referencias de muestra | 706 (680 valores distintos) |
| Referencias de informe | 23 |

La ausencia actual de anomalías no sustituye constraints: dos requests concurrentes pueden romper estas invariantes.

## Drift entre código, migraciones y SQLite

| App | Última aplicada SQLite | Última en worktree | Gap |
|---|---|---|---:|
| company | 0026 | 0027 sin seguimiento | 1 |
| patient | 0015 | 0021, seis sin seguimiento | 6 |
| exam | 0002 | 0004, dos sin seguimiento | 2 |

Campos ausentes o divergentes incluyen firma personalizada, imagen de TypeExam, ampliaciones de longitudes y tres campos clínicos de PatientExam. Esto hace obligatorio reconciliar:

1. código en ejecución real;
2. tabla `django_migrations` de cada base;
3. esquema físico;
4. datos existentes;
5. archivos asociados.

## Archivos y referencias

- Storage actual: filesystem local.
- 483 archivos actuales bajo `media/` excluyendo metadata, aproximadamente 37.7 MB.
- 706 referencias de muestra: 648 empiezan con `/exams/`, 47 son paths absolutos distintos y 11 relativos.
- 23 referencias PDF: mezcla `/media/`, `/exams/` y otros paths absolutos.
- Una resolución portable conservadora encontró 34 archivos de muestra distintos y 2 informes. Esto no prueba que los restantes se hayan perdido: pueden existir fuera del workspace o depender de paths absolutos de otra máquina.
- Los nombres actuales incorporan ID de examen, identificación del paciente, tipo y fecha, exponiendo PII en filesystem, logs y Git.

No debe “arreglarse” ninguna ruta en masa hasta obtener backup y mapa de source→target verificable.

## Recomendaciones de diseño de datos

**Needed now:**

- definir fuente autoritativa y aplicar backups;
- constraints de tenant/ownership en consultas y luego en esquema donde sea posible;
- cambiar los nombres físicos a UUID opacos y mantener metadatos clínicos solo en DB;
- hacer timestamps coherentes e inmutables;
- introducir historial/audit trail para cambios clínicos y de permisos.

**Prepare for later:**

- separar `Exam` como agregado con estado y casos de uso;
- decidir si eliminar FKs redundantes de ExamSample o validarlas con constraints/servicios;
- usar PostgreSQL con índices medidos y storage privado.

**Do not add yet:**

- particionamiento, sharding, bases por tenant, event sourcing o bases separadas por microservicio.
