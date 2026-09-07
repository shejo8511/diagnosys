# Comparación tecnológica y decisiones

## Escala de backend

1 = ajuste muy pobre; 10 = ajuste excelente. En `MIGRATION_COST` y `MIGRATION_RISK`, 10 significa **menor** coste/riesgo. Las puntuaciones ponderan el sistema real: modelos/migraciones Django, auth y sesiones, templates, archivos, Pillow/xhtml2pdf, 62 exámenes locales, cero tests y equipo/operación no documentados.

| Criterion | Django + DRF | FastAPI | NestJS | ASP.NET Core | Spring Boot |
|---|---:|---:|---:|---:|---:|
| DOMAIN_FIT | 10 | 7 | 7 | 8 | 8 |
| BUSINESS_APPLICATION_FIT | 10 | 7 | 8 | 9 | 9 |
| DEVELOPMENT_SPEED | 9 | 8 | 8 | 7 | 6 |
| MAINTAINABILITY | 9 | 8 | 8 | 9 | 9 |
| SECURITY | 9 | 7 | 8 | 9 | 9 |
| PERFORMANCE | 7 | 9 | 8 | 9 | 9 |
| SCALABILITY | 8 | 9 | 9 | 9 | 9 |
| ORM | 10 | 7 | 8 | 9 | 9 |
| DATABASE_MIGRATIONS | 10 | 7 | 8 | 9 | 9 |
| AUTHENTICATION | 10 | 7 | 8 | 9 | 9 |
| AUTHORIZATION | 9 | 7 | 8 | 9 | 9 |
| ADMINISTRATION | 10 | 3 | 4 | 7 | 5 |
| API_SUPPORT | 9 | 10 | 9 | 9 | 9 |
| TESTING | 9 | 9 | 9 | 9 | 9 |
| ASYNC_SUPPORT | 8 | 10 | 9 | 9 | 9 |
| FILE_HANDLING | 9 | 8 | 8 | 9 | 9 |
| IMAGE_PROCESSING | 10 | 10 | 7 | 7 | 7 |
| AI_ML_INTEGRATION | 10 | 10 | 6 | 6 | 7 |
| ECOSYSTEM | 10 | 9 | 9 | 10 | 10 |
| MATURITY | 10 | 8 | 9 | 10 | 10 |
| HIRING | 8 | 8 | 8 | 9 | 9 |
| OPERATIONS | 8 | 8 | 8 | 9 | 9 |
| CLOUD_DEPLOYMENT | 9 | 9 | 9 | 10 | 10 |
| MIGRATION_COST (10=low) | 10 | 5 | 3 | 2 | 2 |
| MIGRATION_RISK (10=low) | 10 | 5 | 3 | 2 | 2 |
| LONG_TERM_EVOLUTION | 9 | 9 | 9 | 10 | 10 |

## Justificación por alternativa

### Django + DRF

- Preserva nueve modelos, 52 migraciones, hashes de password, sesiones y templates.
- El ORM y las transacciones encajan con reglas relacionales/tenant; DRF permite API y OpenAPI sin abandonar el dominio.
- Ecosistema Python es el mejor ajuste para Pillow, PDF y eventual ML.
- Sus protecciones no sustituyen autorización de objeto; los fallos actuales son implementación, no ausencia de capacidad.
- El rendimiento observado no exige cambiar de framework. Antes de ello hay N+1, paginación falsa y filesystem síncrono.

### FastAPI

- Excelente para API async y ML, con OpenAPI/Pydantic nativos.
- No aporta por sí solo ORM, migraciones, admin, auth/session/RBAC equivalente; habría que reconstruirlos e importar datos.
- Podría ser un futuro servicio separado de inferencia/GPU, no el reemplazo del core transaccional.

### NestJS

- Modularidad, TypeScript, OpenAPI y guards son sólidos.
- Requiere elegir/reconstruir ORM, auth, migraciones y todo el comportamiento Django; rompe el stack Python útil para imagen/ML.
- No hay evidencia de equipo Node, carga o integración que compense el riesgo.

### ASP.NET Core

- Identity, authorization policies, performance y operación son excelentes.
- La aplicación debería reescribirse en C#, recrear templates/API/migraciones y validar todos los hashes/datos/archivos.
- No existe requisito corporativo .NET ni cuello de botella que lo justifique.

### Spring Boot

- Muy maduro para dominios empresariales, seguridad y observabilidad.
- Es la opción con mayor ceremonia/coste para el tamaño actual y abandona el ecosistema Python del procesamiento futuro.
- Solo sería razonable por estandarización organizacional fuerte no observada.

## Veredicto backend

**DJANGO VERDICT: MODERNIZE**

**Recommended backend:** Django 5.2 LTS + Django REST Framework 3.16.x, modular monolith, PostgreSQL y sesión same-origin. No reescritura.

## Versiones y ruta

| Concepto | Valor |
|---|---|
| Current host Python | 3.12.10 |
| Current declared Django | 5.1.4, EOL |
| Last committed Django | 4.2.6, también fuera de soporte a la fecha |
| Reproducible runtime | No existe |
| Target Python | **3.13.15** |
| Target Django | **5.2.17 LTS** |
| Target DRF | Rama **3.16.x**, último patch compatible verificado al ejecutar |

Ruta segura:

```text
Snapshot real de producción y worktree
  -> baseline de caracterización con su versión real (4.2.6 o 5.1.4)
  -> último patch de esa serie, solo para diagnóstico
  -> revisar deprecations/breaking changes de cada release intermedia
  -> Python 3.13.15 + Django 5.2.17 LTS
```

Si producción sigue en 4.2.6, no se simula que el worktree 5.1.4 ya fue validado: se prueban en ramas separadas 4.2→5.0→5.1→5.2. Si el runtime real ya es 5.1, el salto objetivo es 5.1→5.2. En ambos casos, migrations y tests deben pasar en cada escalón.

Django 5.2 LTS tiene soporte extendido hasta abril de 2028; Python 3.13 está en bugfix hasta 2029. Django 6.0 incluye Tasks/CSP, pero es no-LTS y no compensa introducir otro escalón ahora. Revaluar Django 6.2 LTS en 2027.

Fuentes: [Django supported versions](https://www.djangoproject.com/download/), [Django/Python compatibility](https://docs.djangoproject.com/en/6.0/faq/install/), [Python 3.13.15](https://www.python.org/downloads/release/python-31315/), [DRF 3.16](https://www.django-rest-framework.org/community/3.16-announcement/).

## Frontend: necesidades reales

- 25 templates y 3,026 líneas.
- CRUD/listas/formularios privados; sin SEO, SSR público ni SSG.
- Una isla compleja: cámara, canvas, detección de congelamiento, upload y galería.
- Autenticación same-origin y datos sensibles favorecen sesión/CSRF.
- Futuro móvil requiere API; no requiere que el navegador sea React.

### Comparación frontend

10 = mejor para este criterio/proyecto; coste/riesgo altos reciben puntuación baja.

| Criterion | Templates modernizados | React+TS+Vite | Next.js | Angular | Templates + TS islands |
|---|---:|---:|---:|---:|---:|
| Ajuste CRUD privado actual | 10 | 8 | 6 | 8 | 10 |
| Interacción cámara | 7 | 10 | 9 | 9 | 9 |
| Reutilizar forms/auth Django | 10 | 5 | 4 | 4 | 9 |
| Type safety frontend | 3 | 10 | 10 | 10 | 9 |
| Testabilidad JS | 5 | 10 | 10 | 10 | 9 |
| SEO/SSR necesario | 10 | 8 | 10 pero innecesario | 8 | 10 |
| Complejidad operativa | 10 | 7 | 5 | 6 | 8 |
| Coste migración | 10 | 4 | 3 | 2 | 8 |
| Riesgo de paridad | 10 | 5 | 4 | 3 | 8 |
| Evolución API/móvil | 8 | 10 | 10 | 10 | 9 |

### FRONTEND VERDICT

**MODERNIZE**

### Recommended frontend

**Django Templates modernizados + módulos TypeScript para las islas interactivas, comenzando por captura; un pequeño bundler como Vite solo al extraer ese módulo.**

No React/Next/Angular ahora. React + TypeScript + Vite queda como opción futura si aparecen varios workflows altamente interactivos, estado cliente complejo o un equipo frontend separado. Next no aporta valor porque no hay páginas públicas/SEO/SSG. Angular es robusto pero desproporcionado.

## Autenticación futura

1. Web same-origin: sesión Django, cookie Secure+HttpOnly+SameSite, CSRF y rotación de sesión.
2. No guardar tokens en `localStorage` ni agregar JWT por moda.
3. Móvil/terceros reales: integrar un Authorization Server OIDC/OAuth2, access tokens breves, scopes y refresh rotation.
4. No convertir DiagnoSys en proveedor OAuth casero.

DRF documenta SessionAuthentication como adecuada para AJAX en el mismo contexto de sesión y exige CSRF en métodos inseguros: [DRF Authentication](https://www.django-rest-framework.org/api-guide/authentication/).

## Comparación de estrategias de modernización

| Option | Benefits | Risks/effort | Verdict |
|---|---|---|---|
| A. Incremental sobre actual | Menor riesgo de datos/paridad; permite seguridad primero | Requiere disciplina para no perpetuar views | **SELECTED** |
| B. Django modernizado + frontend nuevo | UX/type safety | Duplica migración sin necesidad actual | Later, conditional |
| C. Backend Django nuevo + frontend nuevo | Límites limpios | Riesgo alto con cero tests/esquema ambiguo | Reject now |
| D. App desde cero + migración progresiva | Máxima libertad | Funcionalidad oculta, datos/media y auth de alto riesgo | Reject |
| E. Reemplazo total de stack | Estandarización hipotética | Mayor coste/riesgo, sin driver real | Reject |

**OPTION_SELECTED: A.** Aplicar un strangler interno: caso de uso protegido y probado sustituye a view legacy; la URL vieja no se retira hasta paridad, datos y seguridad validados.
