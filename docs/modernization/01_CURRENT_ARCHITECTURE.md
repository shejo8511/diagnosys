# Arquitectura actual

## Identificación del proyecto

| Variable | Valor observado |
|---|---|
| `PROJECT_ROOT` / `DJANGO_ROOT` | `/Users/shejo8511/Desktop/ProyectoDiagnoSys/DiagnoSys/exam_core` |
| `manage.py` | `exam_core/manage.py` relativo al workspace inicial |
| `SETTINGS_MODULE` | `exam_core.settings` |
| Python del host | 3.12.10 |
| Entorno Python | `.venv`, sin Django instalado; solo se observó `pip==25.0.1` |
| Django declarado actual | 5.1.4; último commit declaraba 4.2.6 |
| Base configurada | PostgreSQL (`django.db.backends.postgresql`) en localhost |
| Base disponible para auditoría | `db.sqlite3`; PostgreSQL local no responde |
| `STATIC_ROOT` | `BASE_DIR/staticfiles` |
| `STATICFILES_DIRS` | No configurado |
| `MEDIA_ROOT` | `BASE_DIR/media` |
| Templates | `APP_DIRS=True`, sin `TEMPLATE_DIRS` adicionales |

## Protección Git

- Rama: `main`.
- Último commit: `c45f191 Cambios para firma personalizada y carrucel de imagenes exam`.
- Estado previo a la auditoría: 35 modificados, 18 eliminados y 12 entradas sin seguimiento.
- Entre los cambios funcionales previos hay views, URLs, settings, requirements y templates. La base SQLite también estaba modificada.
- Eliminados previos: `celery.py`, `patient/templates/list_patient.html` y 16 archivos médicos cuyos paths se mantienen redactados.
- Sin seguimiento: `.gitignore`, `.venv/`, nueve migraciones, un `.DS_Store` y otros artefactos.
- Se preservaron todos los cambios; no se ejecutó reset, restore, checkout, clean ni borrado.

Riesgos Git:

- `db.sqlite3` está versionado.
- 22 archivos de `media/` están rastreados; las eliminaciones permanecen recuperables en la historia Git, lo que prolonga la exposición.
- 81 bytecodes y 14 `.DS_Store` están rastreados.
- `.gitignore` es nuevo y no retira archivos ya rastreados.
- `SECRET_DETECTED: exam_core/settings.py:24`.
- `SECRET_DETECTED: exam_core/settings.py:103`.
- `SECRET_DETECTED: ../dianosysprepro.pem:1 aproximada`.

No se inspeccionaron ni se reproducen valores secretos. El `.pem` está fuera del repositorio Django pero dentro del workspace.

## Tipo arquitectónico

**Monolito Django MVT server-side rendered, organizado por apps técnicas/de entidad, con un pequeño API híbrido y un canal WebSocket legacy.** No es todavía un monolito modular: las apps se importan entre sí, los views concentran reglas, persistencia, filesystem, PDF y respuesta HTTP.

```mermaid
flowchart LR
    B[Browser: templates + JS] -->|Session/CSRF| U[Django URL/views]
    B -->|Camera + base64 JPEG| U
    B -. WebSocket legacy .-> C[Channels consumer]
    U --> A[auth.User]
    U --> O[Company/location]
    U --> P[Patient/exams/samples]
    U --> F[Local media filesystem]
    U --> R[xhtml2pdf]
    U --> DB[(Configured PostgreSQL; local unavailable)]
    P -. audited snapshot .-> S[(Tracked SQLite)]
```

## Inventario

| Elemento | Cantidad/evidencia |
|---|---|
| Apps propias | `user`, `company`, `patient`, `exam` |
| Apps Django/terceros instaladas | admin, auth, contenttypes, sessions, messages, staticfiles, template defaultfilters, DRF |
| Modelos propios | 9 |
| Archivos de views | 4; 72 definiciones totales incluyendo helpers y funciones muertas |
| Declaraciones `path()` | 47, incluyendo includes, duplicados y rutas sombra |
| WebSocket routes | 1 |
| Formularios | 12 clases |
| Templates | 25; 3,026 líneas |
| Serializers | 0 |
| APIs DRF | 1 login de sesión |
| JSON/AJAX | ubicación, búsqueda de paciente y captura de imagen |
| Tests | 4 archivos placeholder, 0 casos |
| Migraciones propias | 52 archivos; 9 actuales están sin seguimiento |
| Signals/managers/repositorios | Ninguno |
| Services | Ninguna capa explícita; helpers dentro de views |
| Management commands | Ninguno |

## Configuración y capacidades actuales

| Área | Estado |
|---|---|
| Autenticación | `django.contrib.auth.User`, login/logout de sesión y un POST DRF de login |
| Autorización | `login_required`, comprobaciones puntuales `is_staff`/`is_superuser` solo en UI/listado; sin RBAC coherente ni object permissions |
| Sesiones | Backend Django de base de datos por defecto; 113 sesiones en SQLite |
| CSRF | Middleware activo, neutralizado por 15 usos activos de `@csrf_exempt` |
| CORS | Paquete declarado; no está en `INSTALLED_APPS` ni middleware, sin política efectiva |
| REST | DRF instalado; sin serializers, schema OpenAPI ni permisos globales explícitos |
| JWT | SimpleJWT declarado pero sin uso |
| Static | `STATIC_URL=static/`, `STATIC_ROOT=staticfiles`; assets duplicados y CDNs externos |
| Media | Filesystem local, servido por Django solo con `DEBUG`; rutas manuales con PII |
| Uploads | Logos y logo de tipo de examen mediante `ImageField`; capturas base64 mediante Pillow |
| Email | No configurado ni usado |
| Logging | `print()` disperso; sin logging estructurado |
| Cache | No configurada explícitamente; no hay uso de Redis |
| PDF | `xhtml2pdf` síncrono desde un template y escritura manual de archivos |
| Imagen | Canvas/getUserMedia en navegador, Pillow en backend; sin IA/ML |
| Async | Consumer Channels legacy; Celery contiene solo `debug_task`; no hay tareas de negocio |
| Scheduled jobs | Ninguno |
| Deployment | `gunicorn` declarado; sin Docker, Procfile, nginx, CI/CD, health checks ni documentación |
| Environment | Sin lectura de variables de entorno, sin `.env.example`; secretos inline |

## Apps y responsabilidades

### `user`

- **Propósito:** autenticación, home, registro conjunto User/Company y AJAX de ubicación.
- **Modelos:** ninguno propio; usa `auth.User`.
- **Views/URLs:** signin, signout, home, register, `api/login`, help y dos lookups.
- **Forms/templates:** login, creación/edición de usuario, cambio de contraseña; base, signin, register, home.
- **Permisos:** login en home/registro; endpoints AJAX y help públicos. Registro no valida rol administrativo en servidor.
- **Acoplamiento:** conoce Company, Membership, ubicación y TypeExam; crea directorios de media.
- **Problemas:** logging de objetos/errores, reglas y filesystem dentro del view, API login no apropiada para login CSRF según DRF, duplicación de utilidades de fecha.

### `company`

- **Propósito:** empresas, membresías, países/provincias/ciudades y administración de usuarios.
- **Modelos:** Membership, Country, Province, City, Company.
- **Views/URLs:** CRUD parcial de catálogos, listados, edición de empresa y cambio de contraseña.
- **Forms/templates:** cinco ModelForms y 11 templates no vacíos.
- **Permisos:** listUsers valida `is_staff`; las operaciones de edición y contraseña solo exigen autenticación. Los catálogos aceptan cualquier usuario autenticado.
- **Relaciones:** Company es OneToOne con User y FK a Membership/location.
- **Problemas:** IDOR, CSRF exento, forms de Province/City omiten FKs en `Meta`, redirects incorrectos, N+1, función `listExams` vacía.

### `patient`

- **Propósito:** pacientes, exámenes de pacientes y muestras.
- **Modelos:** Patient, PatientExam, ExamSample.
- **Views/URLs:** listado/búsqueda; el resto son helpers llamados desde `exam`.
- **Permisos:** listado y lookup se filtran por empresa. Los helpers no aplican autorización propia.
- **Relaciones:** depende de Company y TypeExam.
- **Problemas:** lógica clínica y persistencia en helpers de views; `exists()+create/get()` susceptible a carreras; no hay constraints de unicidad; redundancia de company/patient/type en ExamSample.

### `exam`

- **Propósito:** catálogo de tipos, inicio de examen, cámara/captura, selección/diagnóstico, informe PDF, listados globales y WebSocket legacy.
- **Modelos:** TypeExam.
- **Views:** 926 líneas; mezcla de ORM, acceso a filesystem, imagen, PDF, HTML y reglas por nombre literal de examen.
- **Templates:** 10; `streamExam.html` tiene 507 líneas e incorpora un algoritmo de congelamiento de imagen.
- **Permisos:** la mayoría solo exige login; varios objetos no se filtran por empresa y `abrir_pdf` es público.
- **Integraciones:** browser camera, Channels in-memory legacy, Pillow y xhtml2pdf.
- **Problemas:** IDOR/BOLA, duplicación y código muerto, rutas de archivo manuales, CSRF exento, excepciones devueltas, URLs duplicadas, N+1 y operaciones de archivo sin atomicidad.

## Dependencias declaradas

`ACTUALLY_USED` significa import directo o requisito inequívoco de configuración. “Transitiva” significa que no debe fijarse manualmente hasta regenerar un lock desde dependencias directas. El estado de soporte de cada librería no usada se marca conservadoramente como `NOT_SURE`; debe verificarse con `pip-audit` en el entorno reconstruido.

| Name | Version | Category | Purpose / where used | Actually used | Support/security | Action |
|---|---:|---|---|---|---|---|
| alembic | 1.15.2 | DATABASE/UNUSED | Migraciones SQLAlchemy; sin imports | No | NOT_SURE | REMOVE |
| asgiref | 3.8.1 | CORE | Transitiva Django/ASGI | Sí, transitiva | Compatible depende del target | KEEP transitiva/UPDATE |
| blinker | 1.9.0 | WEB/UNUSED | Transitiva Flask | No | NOT_SURE | REMOVE |
| cachetools | 5.5.2 | SECURITY/UNUSED | Transitiva google-auth | No | NOT_SURE | REMOVE |
| certifi | 2025.4.26 | SECURITY/UNUSED | Transitiva requests | No directo | Actualizar transitivamente | REMOVE pin directo |
| charset-normalizer | 3.4.2 | WEB/UNUSED | Transitiva requests | No directo | NOT_SURE | REMOVE pin directo |
| click | 8.1.8 | DEVELOPMENT/UNUSED | CLI Flask | No | NOT_SURE | REMOVE |
| colorama | 0.4.6 | DEVELOPMENT/UNUSED | Transitiva CLI Windows | No | NOT_SURE | REMOVE |
| Django | 5.1.4 | CORE | Framework completo | Sí | **EOL 2025-12-03; concern HIGH** | UPDATE a 5.2 LTS |
| django-cors-headers | 4.6.0 | SECURITY/UNUSED | CORS; no configurado | No efectivo | Paquete no equivale a política | REMOVE ahora; reevaluar si cross-origin |
| djangorestframework | 3.15.2 | WEB | `user/views.py` login | Sí | Superado por 3.16 con soporte 5.2 | UPDATE |
| djangorestframework-simplejwt | 5.3.1 | SECURITY/UNUSED | JWT | No | Añade superficie sin necesidad | REMOVE |
| Flask | 3.1.0 | WEB/UNUSED | Segundo framework | No | NOT_SURE; stack duplicado | REMOVE |
| flask-cors | 5.0.1 | SECURITY/UNUSED | CORS Flask | No | NOT_SURE | REMOVE |
| Flask-Migrate | 4.1.0 | DATABASE/UNUSED | Alembic/Flask | No | NOT_SURE | REMOVE |
| Flask-SQLAlchemy | 3.1.1 | DATABASE/UNUSED | ORM Flask | No | NOT_SURE | REMOVE |
| google-auth | 2.40.2 | SECURITY/UNUSED | OAuth Google | No | NOT_SURE | REMOVE |
| google-auth-httplib2 | 0.2.0 | SECURITY/UNUSED | Google HTTP auth | No | NOT_SURE | REMOVE |
| google-auth-oauthlib | 1.2.2 | SECURITY/UNUSED | Google OAuth | No | NOT_SURE | REMOVE |
| greenlet | 3.1.1 | DATABASE/UNUSED | Transitiva SQLAlchemy | No | NOT_SURE | REMOVE |
| gunicorn | 23.0.0 | DEPLOYMENT | Servidor WSGI declarado, sin config | No verificable | Mantener solo si se adopta WSGI | NOT_SURE/KEEP target |
| httplib2 | 0.22.0 | WEB/UNUSED | Google HTTP | No | NOT_SURE | REMOVE |
| idna | 3.10 | WEB/UNUSED | Transitiva requests | No directo | NOT_SURE | REMOVE pin directo |
| itsdangerous | 2.2.0 | SECURITY/UNUSED | Transitiva Flask | No | NOT_SURE | REMOVE |
| Jinja2 | 3.1.6 | WEB/UNUSED | Templates Flask | No directo | NOT_SURE | REMOVE pin directo |
| Mako | 1.3.10 | WEB/UNUSED | Templates Alembic | No | NOT_SURE | REMOVE |
| MarkupSafe | 3.0.2 | SECURITY/UNUSED | Transitiva Jinja | No directo | NOT_SURE | REMOVE pin directo |
| oauthlib | 3.2.2 | SECURITY/UNUSED | OAuth | No | NOT_SURE | REMOVE |
| packaging | 24.2 | DEVELOPMENT | Transitiva de tooling | No directo | Gestionar transitivamente | REMOVE pin directo |
| psycopg2 | 2.9.10 | DATABASE | Driver PostgreSQL | Potencial | Duplicado con binary | REPLACE por un solo driver soportado |
| psycopg2-binary | 2.9.10 | DATABASE | Driver PostgreSQL precompilado | Potencial | Duplicado; estrategia prod ambigua | REMOVE duplicado / evaluar psycopg 3 |
| pyasn1 | 0.6.1 | SECURITY/UNUSED | Transitiva Google/RSA | No | NOT_SURE | REMOVE |
| pyasn1_modules | 0.4.2 | SECURITY/UNUSED | Transitiva Google/RSA | No | NOT_SURE | REMOVE |
| PyJWT | 2.10.1 | SECURITY/UNUSED | SimpleJWT/Google | No directo | JWT no decidido | REMOVE pin directo |
| pyparsing | 3.2.3 | DEVELOPMENT/UNUSED | Transitiva | No | NOT_SURE | REMOVE |
| python-dateutil | 2.9.0.post0 | CORE/UNUSED | Fechas | No | NOT_SURE | REMOVE |
| python-dotenv | 1.0.0 | SECURITY/UNUSED | `.env`; no se invoca | No | Pin antiguo y falsa expectativa | REMOVE o UPDATE si se adopta explícitamente |
| pytz | 2024.1 | CORE | Utilidades de fecha en tres apps | Sí | Mantenido, pero `zoneinfo` es estándar | REPLACE progresivamente |
| requests | 2.32.3 | WEB/UNUSED | HTTP externo | No | Gestionar solo si aparece integración | REMOVE |
| requests-oauthlib | 2.0.0 | SECURITY/UNUSED | OAuth HTTP | No | NOT_SURE | REMOVE |
| rsa | 4.9.1 | SECURITY/UNUSED | Transitiva Google | No | NOT_SURE | REMOVE |
| setuptools | 75.6.0 | DEVELOPMENT | Build tooling fijado runtime | No directo | No debe ser dependencia de app sin razón | REMOVE pin directo |
| six | 1.16.0 | LEGACY/UNUSED | Compatibilidad Python 2/3 | No | Legacy | REMOVE |
| SQLAlchemy | 2.0.36 | DATABASE/UNUSED | Segundo ORM | No | Stack duplicado | REMOVE |
| sqlparse | 0.5.3 | DATABASE | Transitiva Django | Sí, transitiva | Actualizar con Django | KEEP transitiva/UPDATE |
| tabulate | 0.9.0 | REPORTING/UNUSED | Tablas texto | No | NOT_SURE | REMOVE |
| typing_extensions | 4.12.2 | CORE | Transitiva/type support | No directo | Gestionar transitivamente | REMOVE pin directo |
| tzdata | 2024.1 | CORE | Zonas horarias en plataformas sin tzdb | Potencial | Actualizar transitivamente | KEEP condicional/UPDATE |
| urllib3 | 2.4.0 | WEB/UNUSED | Transitiva requests | No directo | Actualizar transitivamente si se usa | REMOVE pin directo |
| Werkzeug | 3.1.3 | WEB/UNUSED | Transitiva Flask | No | NOT_SURE | REMOVE |

### Imports requeridos pero ausentes

| Dependencia | Uso | Veredicto |
|---|---|---|
| Pillow (`PIL`) | Decodificar/guardar capturas y validar `ImageField` | KEEP y fijar versión compatible tras auditoría |
| xhtml2pdf | Crear el informe PDF | KEEP temporalmente para paridad; evaluar reemplazo solo con golden tests |
| channels | Consumer y ASGI legacy | NOT_SURE; retirar si se confirma que `videoStream` ya no se usa |
| daphne/ASGI server | Despliegue Channels anterior | NOT_SURE; no agregar hasta decidir WebSocket |
| celery | Solo `exam_core/celery.py` y `debug_task` | REMOVE futuro; no tarea de negocio |

## Calidad estructural

| Dimensión | Diagnóstico |
|---|---|
| Coupling | Alto: `exam.views -> patient.views -> company/exam models`; `user.views` conoce casi todo |
| Cohesion | Baja en views; `exam/views.py` reúne más de seis responsabilidades |
| Domain separation | Parcial por nombres de apps, no por reglas ni ownership |
| Business logic | Views y templates; reglas por strings `GASTROSCOPIA`/`COLONOSCOPIA` |
| Model complexity | Modelos simples, pero con relaciones redundantes e invariantes no expresadas |
| Form complexity | Validación parcial; escrituras importantes evitan forms/serializers |
| Template complexity | Un template de 507 líneas; JS inline y paths hardcoded |
| Service layer | Ausente |
| Repositories | Ausentes; ORM directo es aceptable, pero sin query services/scoping común |
| Circular dependency | No ciclo Python directo observado, pero apps mutuamente acopladas conceptualmente |
| Duplicate code | Funciones de fecha, consultas helper, flujos videoStream/streamExam, assets |
| Dead code | `company.listExams`, `saveExams` sombreado, bloque PDF viejo, funciones sin URL |
| Global state | Channels in-memory y filesystem compartido; no aislamiento multi-proceso |
| Module boundaries | No hay API interna ni regla que obligue a filtrar por Company |

## Frontend actual

- Django templates + Bootstrap 4.5 + jQuery 3.5 CDN y jQuery 2.1.1 local en páginas de captura.
- Material Icons, Font Awesome 4.7 y Google Fonts por CDN, sin SRI ni CSP.
- No React, Vue, Angular, HTMX, package.json ni pipeline frontend.
- CRUD/listados principalmente server-rendered.
- El único componente altamente interactivo es captura de cámara: `getUserMedia`, Canvas, detección de congelamiento, compresión JPEG, XHR y galería.
- No existen páginas públicas indexables ni necesidad observada de SEO/SSG/SSR.

## Rendimiento actual

- N+1 en listados de exámenes (`patient`, `type_exam`), usuarios (`user`), provincias (`country`) y ciudades (`country`, `province`).
- Paginación inefectiva donde el template itera el queryset completo: pacientes/exámenes, membresías y tipos de examen.
- PDF hace queries duplicadas a PatientExam, Patient y Company, y se genera dentro del request.
- Selección/diagnóstico hace `get()+save()` por elemento, en dos bucles.
- Captura decodifica base64 completa en memoria, cuenta muestras y escribe al disco en el request; no limita bytes ni píxeles.
- No hay constraints/índices compuestos para los patrones principales de tenant y fecha.
- Escala local observada pequeña: 62 exámenes/706 muestras. Esto no justifica cache distribuida ni microservicios.

## Fuentes de soporte tecnológico

- [Versiones soportadas de Django](https://www.djangoproject.com/download/)
- [Compatibilidad Python/Django](https://docs.djangoproject.com/en/6.0/faq/install/)
- [Django REST Framework 3.16](https://www.django-rest-framework.org/community/3.16-announcement/)
- [Estado de versiones Python](https://devguide.python.org/versions/)
