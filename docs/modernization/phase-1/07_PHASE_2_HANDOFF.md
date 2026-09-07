# Fase 1 — handoff a Fase 2

## Readiness

```text
SAFE_TO_START_CHARACTERIZATION_TESTS = NO
SAFE_TO_START_SECURITY_TESTS = NO
SAFE_TO_UPGRADE_DJANGO = NO
SAFE_TO_MIGRATE_DATABASE = NO
SAFE_TO_REMOVE_SQLITE = NO
SAFE_TO_REMOVE_CELERY = NO
```

La Fase 2 no debe comenzar sobre un runner que no importa URLs/PDF ni sobre una base cuyo puerto y finalidad no están formalizados. Primero deben cerrarse P1-B01 a P1-B08 o existir una autorización explícita que delimite un entorno sintético independiente.

## Precondiciones inmediatas

1. Proporcionar un destino cifrado aprobado y ejecutar backups restaurables de PostgreSQL, SQLite, media y worktree.
2. Confirmar si `diagnosysdb` de localhost:5434 es dataset de trabajo, copia o fuente real.
3. Recuperar los dos archivos históricos de migración `patient` o aprobar su reconstrucción forense.
4. Elegir una de estas rutas de baseline:
   - aportar Python 3.11/lock o imagen histórica; o
   - autorizar versiones PDF/Channels compatibles con Python 3.12, condicionadas a golden/characterization tests.
5. Externalizar la conexión hacia una copia PostgreSQL local segura, sin fallback SQLite.
6. Obtener PASS de imports, `manage.py check` y `showmigrations --plan`.

## Siguiente paso exacto de Fase 2, una vez cumplidas las precondiciones

### 1. Crear infraestructura de tests exclusivamente PostgreSQL

- Base PostgreSQL temporal dedicada, sin datos reales.
- Settings de test mediante variables ficticias.
- Storage temporal fuera de `media/` real.
- Fixtures totalmente sintéticas para dos empresas y roles diferentes.

### 2. Instalar el runner en el baseline bloqueado

- Añadir pytest y pytest-django al entorno de test, no al runtime productivo.
- Ejecutar primero los 0 tests existentes para registrar el punto inicial.
- No actualizar Django, DRF, PDF o Channels en este paso.

### 3. Escribir characterization tests en este orden

1. Login/logout/session y home.
2. Registro y contexto de Company.
3. Catálogos Membership/Country/Province/City/TypeExam.
4. Crear/buscar/listar Patient.
5. Iniciar/reanudar/listar PatientExam.
6. Capturar y seleccionar ExamSample con storage sintético.
7. Guardar interpretación y generar PDF golden sintético.
8. Caracterizar WebSocket legacy para decidir si tiene consumidores.

### 4. Escribir security baseline como tests inicialmente rojos

- Usuario de empresa A no puede leer o modificar objetos de B.
- Anónimo no puede acceder a PDF, media, examen o WebSocket.
- Usuario normal no puede editar otra empresa o contraseña ajena.
- Escrituras de sesión fallan sin CSRF.
- Uploads inválidos no crean fila ni archivo.
- Logs/errores no contienen datos sintéticos marcados como sensibles.

### 5. Gate de salida de Fase 2

- Flujos críticos caracterizados sin datos reales.
- Vulnerabilidades críticas reproducidas mediante tests controlados.
- Matriz de comportamiento y permisos aprobada.
- Ningún fix funcional, migración o upgrade mezclado con la primera captura del baseline.

Solo después se autoriza la fase de security fixes. La actualización a Django 5.2 permanece posterior a tests, fixes y reconciliación de migraciones.
