# Auditoría de seguridad

## Resumen

DiagnoSys procesa identificadores, datos demográficos, imágenes de exámenes, diagnósticos y reportes. El riesgo dominante es **broken access control**: la aplicación confunde “estar autenticado” con “estar autorizado para este objeto”. OWASP clasifica el acceso roto como A01:2025 y recomienda ownership en servidor y deny-by-default; ambos faltan en rutas críticas.

No se realizaron pruebas ofensivas ni se abrieron datos clínicos. Los hallazgos son de revisión estática, configuración y conteos agregados.

## Hallazgos críticos

### SEC-001 — IDOR en empresa y cambio de contraseña

- **Ubicación:** `company/views.py:224-289`.
- **Evidencia:** `company_edit(company_id)` y `change_user_password(user_id)` resuelven IDs globales y solo usan `login_required`; no comprueban staff, superuser ni ownership.
- **Impacto:** cualquier cuenta válida puede modificar datos/usuario de otra empresa y tomar otra cuenta al cambiar su contraseña.
- **Recomendación:** permiso administrativo explícito, queryset scoped antes de `get_object_or_404`, deny-by-default y tests cross-role/cross-company.

### SEC-002 — PDF clínico público y path no confiable

- **Ubicación:** `exam/views.py:917-925`, URL `abrir_pdf/<exam_id>`.
- **Evidencia:** no `login_required`; obtiene PatientExam global y concatena `BASE_DIR + exam.exam_url` antes de `open()`.
- **Impacto:** lectura de informes por enumeración de IDs; si una ruta se altera en DB, lectura local arbitraria dentro de los permisos del proceso.
- **Recomendación:** autenticación, autorización por empresa/rol, storage API sin concatenación, nombres opacos, respuesta privada y log de acceso.

### SEC-003 — Lectura/escritura clínica cruzada por IDs

- **Ubicación:** `exam/views.py:141-172`, `238-297`, `681-847`.
- **Evidencia:** listado global sin Company; detalle por exam ID; POST de diagnóstico consulta PatientExam y ExamSample globales; captura acepta `idExam` del cliente sin comprobar agregado/tenant.
- **Impacto:** exposición y alteración de diagnósticos, muestras y resultados de otra empresa; creación de relaciones inconsistentes.
- **Recomendación:** un único `ExamAccessPolicy`, querysets obligatoriamente scoped y validación de que sample/patient/type/company pertenecen al examen.

### SEC-004 — Secretos y PHI versionados

- **Ubicación:** settings, `db.sqlite3`, historial `media/` y un `.pem` en el workspace.
- **Indicadores:** `SECRET_DETECTED: exam_core/settings.py:24`, `SECRET_DETECTED: exam_core/settings.py:103`, `SECRET_DETECTED: ../dianosysprepro.pem:1 aproximada`.
- **Impacto:** falsificación de sesiones si la SECRET_KEY fue usada, acceso a DB/infraestructura, exposición permanente en clones/historia y copias.
- **Recomendación:** asumir compromiso, rotar credenciales/clave/certificado, inventariar accesos, mover secretos a secret manager/env, dejar de rastrear DB/media y planificar limpieza de historia con backup y coordinación. No basta añadir `.gitignore`.

## Hallazgos altos

### SEC-005 — DEBUG y excepciones en un host de producción

- `DEBUG=True` y `ALLOWED_HOSTS` incluye dominios públicos.
- Views devuelven/renderizan `Exception` y hacen `print()` de rutas, objetos y texto clínico.
- Riesgo: stack traces con settings/variables, PHI en logs y reconocimiento interno.
- Acción: settings separados, `DEBUG=False`, error IDs opacos, logging con redacción y `check --deploy` en CI.

### SEC-006 — CSRF deshabilitado en escrituras

- Hay 15 decoradores `@csrf_exempt` activos, incluso catálogo, captura, diagnóstico y listados.
- Los templates ya emiten tokens en muchos casos, por lo que la exención es innecesaria y peligrosa.
- Acción: eliminar exenciones después de tests, exigir POST/PATCH, validar Origin/CSRF y usar login estándar. DRF advierte que su SessionAuthentication no es adecuada para implementar un login anónimo sin protección CSRF.

### SEC-007 — Autorización de administración solo en la UI

- El menú oculta funciones con `user.is_superuser`; el backend de registro, catálogos y tipos de examen no replica el control.
- `listUsers` usa `is_staff`, pero sus acciones no.
- Acción: matriz RBAC central, permissions codificadas y política global deny-by-default.

### SEC-008 — Media local, predecible y no privada

- Paths y filenames incluyen username, exam ID, identificación, tipo y fecha.
- Media se sirve por URL en DEBUG y fue versionada.
- No hay autorización de objeto en storage, expiración, cifrado documentado ni separación public/private.
- Acción: claves UUID, bucket/container privado, endpoint autorizado o URL firmada breve, cifrado, retención y backup.

### SEC-009 — Upload/captura sin límites suficientes

- Captura recibe base64 completa, decodifica con Pillow y guarda sin límite explícito de request, bytes, dimensiones o cuota.
- ImageFields dependen de Pillow, ausente de requirements; no hay límite de logo/tipo, antivirus ni normalización.
- Riesgo: decompression bombs, agotamiento de memoria/disco, archivo malicioso y DoS.
- Acción: límites en proxy/Django, validar magic bytes/MIME/dimensiones, re-encode seguro, cuotas y storage temporal.

### SEC-010 — WebSocket legacy sin autorización/origin/transport seguro

- `VideoConsumer.connect()` acepta la conexión y room name sin comprobar `scope.user`, Company ni rol.
- Usa `ws://`, no `wss://`; no se observa `AllowedHostsOriginValidator`.
- El room se deriva de valor visible y el contenido se retransmite completo.
- Acción: retirar si está muerto. Si se conserva: WSS, origin validator, autenticación, room opaco y membership server-side, límites de mensaje y auditoría.

### SEC-011 — Sin controles de seguridad operativa

- No rate limiting en login/captura/PDF; sin alertas, audit log, error tracking ni request IDs.
- No configuración explícita de HTTPS redirect, HSTS, cookies Secure o CSP.
- Acción: controles por entorno y reverse proxy confiable, con pruebas de cabeceras.

## Hallazgos medios

| ID | Problema | Ubicación/impacto | Recomendación |
|---|---|---|---|
| SEC-012 | Logout por GET | `user.singout`; logout CSRF y semántica insegura | POST + CSRF |
| SEC-013 | Sin historial clínico | `save()` sobrescribe diagnóstico/reporte | Audit event append-only con actor/fecha/request ID |
| SEC-014 | Invariantes solo en Python | create patient/exam usa `exists()` | constraints + transacción/IntegrityError |
| SEC-015 | API sin política global | Sin `REST_FRAMEWORK` auth/permissions/throttling | `IsAuthenticated` default y permisos por caso |
| SEC-016 | Dependencias incoherentes/EOL | Django 5.1.4 EOL; imports faltantes; no audit | lock hashes, Renovate/Dependabot, `pip-audit` |
| SEC-017 | CDNs sin SRI/CSP | base template | self-host o SRI, CSP, versiones soportadas |
| SEC-018 | Sesiones sin política propia | defaults no documentados, 113 filas locales | TTL, logout server-side, limpieza y revocación |
| SEC-019 | Errores devueltos al usuario | múltiples `except Exception` | 4xx/5xx estables sin datos internos |
| SEC-020 | Campos clínicos sin validación de caso de uso | POST directo a modelos | serializers/forms y límites de dominio |
| SEC-021 | URLs y rutas duplicadas | sombras y funciones legacy | inventario/retirada tras caracterización |

## Hallazgos bajos/informativos

| ID | Nivel | Observación |
|---|---|---|
| SEC-022 | LOW | Usernames y Company se muestran en UI/log; aplicar minimización |
| SEC-023 | LOW | Endpoint de ubicación público filtra solo datos de catálogo; documentar intención |
| SEC-024 | INFORMATIONAL | ORM de Django evita SQL injection directa; no se encontraron raw SQL |
| SEC-025 | INFORMATIONAL | Autoescape de templates está activo; no se observó `|safe` en datos clínicos |
| SEC-026 | INFORMATIONAL | Passwords se guardan con `set_password`/UserCreationForm; no se observó almacenamiento plaintext activo |
| SEC-027 | INFORMATIONAL | SQLite pasa FK check; integridad histórica local es consistente en las relaciones verificadas |

## Revisión de settings de seguridad

| Setting/control | Estado observado | Estado objetivo producción |
|---|---|---|
| DEBUG | `True` | `False` |
| SECRET_KEY | inline | Secret manager/env; rotada |
| ALLOWED_HOSTS | lista fija con producción | Env estricta |
| SESSION_COOKIE_SECURE | no definido | `True` |
| SESSION_COOKIE_HTTPONLY | no definido; default Django suele ser true | Definir/testear `True` |
| SESSION_COOKIE_SAMESITE | no definido | `Lax` para same-origin, revisar integración |
| CSRF_COOKIE_SECURE | no definido | `True` |
| CSRF_TRUSTED_ORIGINS | no definido | Solo orígenes necesarios |
| SECURE_SSL_REDIRECT | no definido | `True` detrás de proxy bien configurado |
| SECURE_HSTS_SECONDS | no definido | Activación gradual tras validar HTTPS |
| SECURE_HSTS_INCLUDE_SUBDOMAINS | no definido | Evaluar dominio completo |
| SECURE_HSTS_PRELOAD | no definido | Solo tras preparación formal |
| SECURE_CONTENT_TYPE_NOSNIFF | no definido | `True` y test |
| X_FRAME_OPTIONS | middleware presente; default dependiente de versión | `DENY` salvo caso documentado |
| SECURE_REFERRER_POLICY | no definido | Política explícita |
| CSP | no existe | CSP primero report-only, luego enforcement |

## Matriz mínima de autorización futura

| Recurso/acción | Usuario empresa | Admin plataforma | Regla de objeto |
|---|---|---|---|
| Patient leer/crear | Sí | Solo soporte autorizado | `patient.company_id == actor.company_id` |
| Exam leer/capturar/diagnosticar | Sí | Solo rol clínico/soporte explícito | `exam.company_id == actor.company_id` |
| PDF leer | Sí | Auditado | misma empresa + permiso clínico |
| Company editar | Solo propia y campos permitidos | Sí | owner/rol |
| Password cambiar | Propia mediante flujo dedicado | Admin con permiso y auditoría | no ID libre |
| Membership/location/type | No por defecto | Admin catálogo | permiso explícito |
| Listado global | No | Admin/soporte | razón y auditoría |

## Pruebas de seguridad obligatorias

1. Cada endpoint con usuario A y objeto de empresa B debe dar 404/403 sin filtrar existencia.
2. Anónimo no puede leer media, PDF, examen ni WebSocket.
3. Usuario normal no puede registrar empresas, editar catálogos ni cambiar passwords ajenos.
4. Unsafe methods fallan sin CSRF bajo sesión.
5. Capturas sobre límite/MIME incorrecto/dimensiones extremas fallan sin persistir fila/archivo.
6. Logs no contienen identificación, nombre, diagnóstico, paths sensibles ni credenciales.
7. Rate limiting y lockout no permiten enumerar cuentas ni agotar PDF/captura.

## Prioridad de remediación

1. Contener SEC-001/002/003/004.
2. Desactivar DEBUG productivo y limpiar logging de PHI.
3. Restaurar CSRF y permisos deny-by-default.
4. Proteger storage/media.
5. Reproducir dependencias y ejecutar análisis SAST/dependency audit.
6. Incorporar auditoría, rate limits y headers.

Fuentes: [OWASP A01:2025 Broken Access Control](https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/), [Django deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/), [DRF authentication](https://www.django-rest-framework.org/api-guide/authentication/).
