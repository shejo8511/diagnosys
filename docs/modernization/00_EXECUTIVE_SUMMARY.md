# DiagnoSys — resumen ejecutivo de modernización

**Fecha de auditoría:** 2026-08-29<br>
**Alcance:** lectura, diagnóstico, comparación, diseño y planificación. No se modificó código ni datos.<br>
**Proyecto real:** `/Users/shejo8511/Desktop/ProyectoDiagnoSys/DiagnoSys/exam_core`<br>
**Confianza:** alta para el código y el SQLite local; media para el entorno productivo, que no está documentado ni accesible desde este workspace.

## Decisión

DiagnoSys debe **mantener y modernizar Django** mediante una migración incremental sobre el sistema actual. La opción seleccionada es **A: modernización incremental**, con límites de dominio y sustitución progresiva de rutas (strangler interno), no una reescritura.

| Área | Decisión |
|---|---|
| Backend | Django 5.2 LTS + Django REST Framework 3.16.x, en monolito modular |
| Python | 3.13 en su último parche; 3.12 puede usarse como escalón de estabilización |
| Frontend | Plantillas Django modernizadas; JavaScript de captura extraído a módulos TypeScript cuando se estabilice. No React ahora |
| Base de datos | PostgreSQL soportado, con reconciliación y migración ensayada del SQLite si este contiene datos autoritativos |
| Autenticación web | Sesiones Django, cookies `HttpOnly`, `Secure`, `SameSite` y CSRF |
| Clientes móviles/terceros | Preparar OAuth2/OIDC cuando exista un cliente real; no JWT propio ahora |
| Archivos | Almacenamiento privado mediante la abstracción de storage de Django; object storage en producción |
| Celery | `NOT CURRENTLY USED`; retirar después de caracterizar y comprobar el flujo, no en esta ejecución |
| Redis | `NOT USED`; no agregar |
| Microservicios | No. Mantener monolito modular; IA/GPU es solo un posible punto futuro de extracción |

## Por qué Django sigue siendo la mejor opción

El dominio real es una aplicación administrativa y clínica con usuarios, empresas, pacientes, exámenes, imágenes, informes y reglas de autorización. Django ya aporta ORM, migraciones, autenticación, sesiones, CSRF, formularios y administración. El principal problema encontrado no es una limitación del framework, sino controles de acceso ausentes, mezcla de responsabilidades, configuración no reproducible y falta total de pruebas. Reescribir en FastAPI, NestJS, ASP.NET Core o Spring Boot conservaría esos riesgos y añadiría una migración completa de datos, autenticación y comportamiento.

La versión declarada en el worktree, Django 5.1.4, ya está fuera de soporte. Django 5.2 LTS recibe correcciones de seguridad y pérdida de datos hasta abril de 2028; por estabilidad es un objetivo mejor que la rama no-LTS 6.0. La recomendación exacta se justifica en `06_TECHNOLOGY_COMPARISON.md`.

## Estado comprobado

- El directorio inicialmente abierto no era un repositorio; el repositorio real está en `exam_core/`.
- Rama `main`, alineada visualmente con `origin/main`, pero con **35 modificados, 18 eliminados y 12 entradas sin seguimiento** antes de esta auditoría.
- Hay 16 rutas de media médica marcadas como eliminadas; sus nombres se omiten para no reproducir identificadores sensibles.
- `db.sqlite3`, 22 archivos bajo `media/`, 81 archivos `__pycache__` y 14 `.DS_Store` están o estuvieron versionados.
- `.gitignore` existe solo como archivo nuevo sin seguimiento, por lo que aún no protege el historial.
- El entorno `.venv` solo contiene `pip`; Django no está instalado.
- El host usa Python 3.12.10. `requirements.txt` declara Django 5.1.4, pero omite `channels`, `Pillow` y `xhtml2pdf`, todos importados por el código.
- La configuración actual apunta a PostgreSQL local, pero `localhost:5432` no responde. La única base inspeccionable es el SQLite versionado.
- SQLite pasa `PRAGMA quick_check` y no presenta violaciones FK; contiene 5 usuarios, 5 empresas, 6 pacientes, 62 exámenes y 706 muestras.
- SQLite tiene migraciones aplicadas solo hasta `company.0026`, `patient.0015` y `exam.0002`; hay nueve migraciones posteriores sin seguimiento.
- Existen 706 referencias de muestras y 23 de informes. En una comprobación portable solo se resolvieron 34 archivos de muestra distintos y 2 informes; las rutas usan al menos cuatro convenciones distintas. No se abrió ningún archivo clínico.
- Hay 25 templates, 47 declaraciones `path()`, una ruta WebSocket, nueve modelos propios, doce formularios y **cero pruebas implementadas**.

## Hallazgos críticos

1. **Autorización rota e IDOR:** cualquier usuario autenticado puede editar cualquier empresa y cambiar la contraseña de cualquier usuario variando el ID (`company/views.py:224-289`).
2. **Exposición de informes:** `abrir_pdf` no exige autenticación ni valida empresa/propiedad y abre una ruta tomada de base de datos (`exam/views.py:917-925`).
3. **Lectura y escritura cruzadas:** listados, detalle, selección de muestras y generación de reportes aceptan IDs sin filtrar por la empresa del usuario (`exam/views.py:141-172`, `681-847`).
4. **Secretos y datos sensibles en el árbol Git:** clave Django y credencial PostgreSQL embebidas, un archivo `.pem` en el workspace, SQLite con datos y media históricamente versionados. Todos deben tratarse como comprometidos y rotarse; no se muestran valores.
5. **Configuración productiva insegura:** `DEBUG=True`, sin endurecimiento explícito de HTTPS/cookies/HSTS, respuestas con excepciones y numerosos `@csrf_exempt`.
6. **Fuente de verdad ambigua:** configuración PostgreSQL no disponible, SQLite modificado y nueve migraciones no registradas/aplicadas. Migrar sin reconciliar puede perder campos, archivos o datos.
7. **Build no reproducible:** entorno vacío y requirements incompatibles con los imports reales; no hay lock, Docker, CI ni instrucciones de despliegue.

## Riesgo

**Riesgo global de migración: HIGH.** El volumen local es pequeño y la arquitectura es recuperable, pero la combinación de datos sensibles, cero pruebas, autorización rota, esquema divergente, referencias de archivos no portables y worktree sucio impide un cambio seguro directo.

## Orden recomendado

1. Congelar cambios funcionales y preservar el worktree actual en una rama/commit de respaldo autorizado.
2. Realizar backup cifrado e inventario de SQLite, PostgreSQL real y media; decidir formalmente cuál es la fuente de verdad.
3. Rotar los secretos detectados y retirar secretos/datos del seguimiento futuro sin reescribir historia todavía.
4. Reconstruir un entorno reproducible de caracterización, sin saltar aún a la arquitectura objetivo.
5. Añadir pruebas de autorización, aislamiento por empresa y flujos clínicos críticos.
6. Corregir inmediatamente IDOR, descarga pública de PDF y escrituras sin ownership.
7. Reconciliar migraciones y ensayar SQLite/PostgreSQL con validaciones de filas, FK y archivos.
8. Extraer reglas de examen/captura/reporte a servicios del dominio y publicar una API `/api/v1` por casos de uso.
9. Modernizar templates y JavaScript por módulos; reconsiderar React solo si la interacción real crece más allá de este mapa.
10. Incorporar CI, observabilidad, contenedores y un ensayo completo de rollback antes del corte.

## Condición de parada

Esta auditoría no autoriza upgrades, instalaciones, migraciones, cambios de autenticación, movimientos de media ni correcciones de código. El siguiente paso ejecutable requiere la instrucción explícita **“CONTINUAR CON LA MIGRACIÓN DE DIAGNOSYS”** y debe comenzar por protección y caracterización, no por React ni por una reescritura.
