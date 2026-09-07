# Mapa funcional actual

## Actores observados

| Actor | Evidencia | Capacidades reales |
|---|---|---|
| Usuario no autenticado | signin, API login, help, PDF público accidental | Iniciar sesión; actualmente también puede abrir PDF por ID, lo cual es una vulnerabilidad |
| Usuario de empresa | `auth.User` OneToOne Company | Crear/reutilizar paciente, iniciar examen, capturar muestras, diagnosticar, generar/ver informes de su flujo |
| Staff | `is_staff` solo en `listUsers` | Ver lista global de empresas; las rutas de edición no vuelven a validar staff |
| Superuser | Condición de template | Navegación a registro, catálogos y listado global; varias rutas no lo exigen en servidor |
| Emisor WebSocket legacy | Room name suministrado por URL | Publicar frames a cualquier grupo nombrado; sin control de ownership observado |

No existe un rol clínico explícito, membresía de múltiples usuarios a una empresa ni permisos por acción. `Membership.connections` no se usa para limitar sesiones.

## Flujo principal real

```mermaid
flowchart TD
    A[Usuario inicia sesión] --> B[Home consulta Company y TypeExam]
    B --> C[Ingresa identificación, nacimiento, nombre y tipo]
    C --> D{Paciente existe en la empresa}
    D -- No --> E[Crear Patient y calcular edad]
    D -- Sí --> F[Reutilizar Patient]
    E --> G{Ya existe examen mismo paciente/tipo/empresa/día}
    F --> G
    G -- No --> H[Crear PatientExam]
    G -- Sí --> I[Reutilizar PatientExam]
    H --> J[Abrir cámara local]
    I --> J
    J --> K[Detectar frame congelado o tecla C]
    K --> L[Enviar JPEG base64]
    L --> M[Guardar archivo local y ExamSample]
    M --> N[Seleccionar muestras y escribir diagnósticos]
    N --> O[Actualizar resumen/motivo/resultados/procedimientos]
    O --> P[Renderizar PDF y persistir exam_url]
    P --> Q[Listar exámenes y abrir PDF]
```

## Catálogo funcional completo

### Identidad y sesión

| Función | Ruta | Comportamiento |
|---|---|---|
| Inicio de sesión HTML | `/user/signin/` | Form Django, autentica y crea sesión |
| Inicio de sesión JSON | `/user/api/login/` | DRF POST, autentica y crea la misma sesión; no emite JWT |
| Cierre de sesión | `/user/signout/` | GET que invalida sesión |
| Home | `/`, `/user/`, `/user/home/`, rutas duplicadas bajo `/exam/` | Carga empresa del usuario y tipos de examen |
| Ayuda | `/user/help/` | Intenta renderizar `help.html`, no encontrado en inventario |

### Administración de empresas y usuarios

| Función | Ubicación | Datos/efectos |
|---|---|---|
| Registrar usuario + empresa | `user.register` | Crea User, Company, asigna Membership y crea carpeta por username |
| Listar empresas/usuarios | `company.listUsers` | Búsqueda y paginación global, solo `is_staff` |
| Editar empresa/usuario | `company.company_edit` | Actualiza Company y campos básicos User |
| Cambiar contraseña | `company.change_user_password` | `set_password()` para user ID enviado |
| Firma personalizada | Company + report template | Texto opcional al pie del informe |

### Catálogos

| Función | Modelos | Alcance |
|---|---|---|
| Membresías | Membership | Crear y listar |
| Países | Country | Crear y listar |
| Provincias | Province | Crear/listar; lookup por país |
| Ciudades | City | Crear/listar; lookup por provincia |
| Tipos de examen | TypeExam | Crear/listar/editar nombre, descripción e imagen |

Los catálogos se muestran solo a superuser en el menú, pero las views no aplican de forma consistente ese permiso.

### Pacientes

| Función | Entrada | Salida/efecto |
|---|---|---|
| Lookup/autocomplete | identificación + sesión | nombre y nacimiento del paciente de la misma empresa |
| Crear/reutilizar | identificación, nombre, nacimiento, empresa | Patient nuevo o ID existente |
| Calcular edad | fecha de nacimiento | entero persistido; puede quedar desactualizado |
| Listar exámenes de pacientes | search term, empresa | Exámenes de la empresa, búsqueda por identificación/nombre |

### Examen y captura

| Función | Entrada | Salida/efecto |
|---|---|---|
| Iniciar/reanudar examen del día | Patient, TypeExam, Company, fecha | PatientExam |
| Cámara local actual | browser `getUserMedia` | Video en browser; no necesita WebSocket |
| Detección de congelamiento | frames 64x64 cada 100 ms | Captura automática una vez por pausa |
| Captura manual | tecla `C` | JPEG base64 al backend |
| Persistir muestra | imagen + IDs | archivo en media y ExamSample |
| Galería | muestras existentes | miniaturas más recientes |

### Diagnóstico e informe

| Función | Entrada | Efecto |
|---|---|---|
| Seleccionar muestras | IDs en checkboxes | Marca `ExamSample.select=True`; no desmarca selecciones retiradas |
| Diagnóstico por muestra | textarea paralelo | Actualiza diagnóstico de IDs enviados |
| Datos generales | texto | Actualiza diagnóstico general y, para dos nombres literales, motivo/resultados/procedimientos |
| Plantillas sugeridas | botones JS | Inserta texto médico predefinido en el navegador |
| PDF | Company, Patient, PatientExam, muestras | Renderiza HTML con xhtml2pdf, sobrescribe archivo y guarda ruta |
| Abrir informe | exam ID | FileResponse desde ruta guardada |
| Detalle global | exam ID | Datos clínicos y muestras; intended para superuser, sin check de servidor |

### Video WebSocket legacy

```mermaid
sequenceDiagram
    participant Sender as Emisor no identificado
    participant WS as VideoConsumer
    participant Browser as videoStream.html
    Sender->>WS: frame/base64 a room name
    WS-->>Browser: broadcast del texto completo
    Browser->>Browser: detecta 1 s sin cambio
    Browser->>Django: captura legacy
```

El home actual usa `streamExam`, que obtiene la cámara directamente. `videoStream` y Channels parecen un camino anterior; el consumer sigue cableado en ASGI, pero las dependencias faltan y el formulario hacia esa view está comentado. Debe caracterizarse como legacy antes de retirarlo.

## Flujos administrativos

```mermaid
flowchart LR
    SU[Superuser UI] --> R[Registrar User + Company]
    R --> M[Elegir Membership]
    R --> L[Elegir Country/Province/City]
    R --> FS[Crear carpeta local]
    SU --> C[Catálogos globales]
    ST[Staff] --> UL[ListUsers]
    UL --> CE[Company edit]
    UL --> PW[Password change]
```

La UI sugiere privilegios, pero CE/PW y varios catálogos no hacen la misma comprobación en backend.

## Estados y reglas implícitas

- Todos los modelos de dominio tienen `enabled`; no hay borrado lógico formal ni filtros manager.
- Un paciente se considera igual por `(identification, company)` solo en código.
- Un examen se reutiliza por `(patient, type_exam, company, date_exam)` solo en código.
- Un examen no tiene enum de estado; la existencia de muestras, selección, diagnóstico y PDF actúa como estado implícito.
- Las muestras seleccionadas nunca se restablecen a falso al reenviar el formulario.
- Las reglas de campos adicionales dependen del texto exacto del nombre del tipo de examen.
- Archivos y filas no comparten una transacción; un fallo deja huérfanos o referencias rotas.

## Funcionalidad incompleta o muerta

- `company.views.listExams` es `pass` y su template está vacío.
- Dos rutas idénticas `reports/reportExam01/`; la primera sombrea `saveExams`.
- `saveExams` exige `idExam` pero su URL no lo entrega.
- `ReportExam01.as_view()` no implementa `get`/`post`; la ruta directa devolvería método no permitido.
- `download_pdf`, `record_diagnostic` y `guardar_select_diagnostic` no están publicados en URLs.
- `help.html` no existe en los templates inventariados.
- El bloque viejo de ReportLab dentro de `videoStream` es inalcanzable en los flujos normales y usa imports comentados.
- Admin Django no registra modelos.

## Problemas funcionales que deben caracterizarse

1. Qué ocurre al iniciar dos exámenes del mismo tipo el mismo día para el mismo paciente.
2. Si “reutilizar examen del día” es regla de negocio o accidente.
3. Si una muestra desmarcada debe quedar `select=False`.
4. Cuáles tipos necesitan motivo/resultados/procedimientos sin depender del nombre.
5. Si el WebSocket aún tiene usuarios reales.
6. Qué SQLite/PostgreSQL/media es autoritativo.
7. Cómo debe acceder un staff a datos de todas las empresas y cómo se audita.
8. Qué información exacta debe contener el PDF y qué paridad visual es obligatoria.
