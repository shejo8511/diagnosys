# Fase 1 — baseline Git

## Identidad del baseline

| Campo | Valor |
|---|---|
| Fecha de captura | 2026-08-29, America/Guayaquil |
| Repositorio | `/Users/shejo8511/Desktop/ProyectoDiagnoSys/DiagnoSys/exam_core` |
| Rama | `main` |
| HEAD | `c45f19188b3b990dd2fb39a9387204199d6cf261` |
| Commit | `c45f191 Cambios para firma personalizada y carrucel de imagenes exam` |
| Upstream | `origin/main`, sin commits locales ahead/behind observados |
| Worktree limpio antes de Fase 1 | NO |
| Modificados rastreados | 35 |
| Eliminados rastreados | 18 |
| Entradas untracked agrupadas por `git status` | 13 |
| Archivos untracked físicos | 46 |

Este estado incluye los 24 documentos de la auditoría anterior, que ya existían antes de iniciar Fase 1. Ninguno de los cambios siguientes fue descartado, confirmado, movido o sobrescrito.

## Archivos modificados antes de Fase 1

Los 35 modificados son 31 paths no clínicos y 4 paths bajo `media/`. Los cuatro nombres de media permanecen redactados.

```text
.DS_Store
company/__pycache__/urls.cpython-311.pyc
company/__pycache__/views.cpython-311.pyc
company/templates/list_patient.html
db.sqlite3
exam/.DS_Store
exam/__pycache__/consumers.cpython-311.pyc
exam/__pycache__/forms.cpython-311.pyc
exam/__pycache__/models.cpython-311.pyc
exam/__pycache__/urls.cpython-311.pyc
exam/__pycache__/views.cpython-311.pyc
exam/consumers.py
exam/templates/.DS_Store
exam/templates/reports/reportExam01.html
exam/templates/stream/listExams.html
exam/templates/stream/streamExam.html
exam/views.py
exam_core/__pycache__/settings.cpython-311.pyc
exam_core/__pycache__/urls.cpython-311.pyc
exam_core/settings.py
exam_core/urls.py
patient/__pycache__/models.cpython-311.pyc
patient/__pycache__/urls.cpython-311.pyc
patient/__pycache__/views.cpython-311.pyc
patient/urls.py
patient/views.py
requirements.txt
static/favicon.ico
user/__pycache__/urls.cpython-311.pyc
user/__pycache__/views.cpython-311.pyc
user/templates/home.html
media/[REDACTED_MEDICAL_MEDIA_PATHS: 4]
```

## Archivos eliminados antes de Fase 1

```text
celery.py
patient/templates/list_patient.html
media/[REDACTED_MEDICAL_MEDIA_PATHS: 16]
```

Total: 18. Los 16 nombres clínicos no se reproducen.

## Archivos sin seguimiento antes de Fase 1

### Configuración y entorno

```text
.gitignore
.venv/bin/Activate.ps1
.venv/bin/activate
.venv/bin/activate.csh
.venv/bin/activate.fish
.venv/bin/pip
.venv/bin/pip3
.venv/bin/pip3.12
.venv/bin/python
.venv/bin/python3
.venv/bin/python3.12
.venv/pyvenv.cfg
exam_core/.DS_Store
```

### Migraciones locales

```text
company/migrations/0027_company_custom_signature_text_and_more.py
exam/migrations/0003_typeexam_type_exam_url.py
exam/migrations/0004_alter_typeexam_type_exam_url.py
patient/migrations/0016_alter_patient_full_name_alter_patientexam_exam_url.py
patient/migrations/0017_alter_examsample_diagnostic_alter_examsample_name_and_more.py
patient/migrations/0018_alter_examsample_url_folder_sample.py
patient/migrations/0019_alter_examsample_diagnostic_alter_examsample_name_and_more.py
patient/migrations/0020_alter_examsample_sample_url_and_more.py
patient/migrations/0021_patientexam_additional_procedures_and_more.py
```

### Documentación existente

- Los 18 archivos bajo `docs/modernization/` de la auditoría inicial.
- Los 6 ADR bajo `docs/adr/`.

Total físico: 46 archivos untracked.

## Resumen de diferencias rastreadas

`git diff --stat` reportó 53 paths rastreados, 412 inserciones y 1.425 eliminaciones. Incluye binarios, `db.sqlite3` y 20 paths de media. El diff contiene cambios funcionales previos en settings, URLs, views, consumers, templates y requirements.

## Archivos potencialmente sensibles

- `db.sqlite3`: datos legacy con información sensible.
- `media/[REDACTED]`: 20 paths modificados/eliminados.
- `exam_core/settings.py`: secretos inline.
- `../dianosysprepro.pem`: clave/certificado fuera del repositorio Django pero dentro del workspace.

Indicadores, sin valores:

```text
SECRET_DETECTED: exam_core/settings.py:24
SECRET_DETECTED: exam_core/settings.py:103
SECRET_DETECTED: ../dianosysprepro.pem:1 aproximada
```

## Preservación

- No se ejecutó `reset`, `clean`, `checkout`, `restore`, `stash`, `commit`, `merge`, `rebase` ni `push`.
- No se borró ni se modificó `db.sqlite3` o `media/`.
- El manifiesto documenta el estado previo a los archivos de Fase 1.
- `.gitignore` se endureció después de esta captura; las reglas no desversionan artefactos existentes.

## Patch binario

`PATCH_BACKUP_NOT_CREATED`.

`git diff --binary` contiene secretos y binarios clínicos. No se encontró un destino cifrado aprobado fuera del repositorio, por lo que guardar un patch plaintext habría creado una copia sensible nueva.

Comando manual exacto, a ejecutar solo después de sustituir el path por un volumen cifrado y protegido:

```bash
umask 077; git -C "/Users/shejo8511/Desktop/ProyectoDiagnoSys/DiagnoSys/exam_core" diff --binary | /usr/local/bin/openssl enc -aes-256-cbc -salt -pbkdf2 -out "/ABSOLUTE/ENCRYPTED/PATH/diagnosys-c45f191-worktree.patch.enc"
```

El patch cubre cambios rastreados, no archivos untracked. Los untracked requieren un mecanismo de backup cifrado separado y aprobado; no deben copiarse indiscriminadamente `.venv`, SQLite, media, PEM o secretos.
