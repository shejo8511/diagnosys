# Análisis de Celery, Redis y procesamiento asíncrono

## Detección

| Señal | Resultado |
|---|---|
| `exam_core/celery.py` | Existe |
| `celery.py` raíz | Marcado como eliminado antes de auditoría; duplicaba debug task |
| `tasks.py` | Ninguno |
| `@shared_task` | 0 |
| `@app.task` | 1, `debug_task` |
| `CELERY_*` settings | Ninguno |
| Broker/result backend | Ninguno |
| Celery en requirements | No |
| Redis/redis URL/código | No |
| RabbitMQ/amqp | No |
| Beat/periodic/crontab | No |
| Import de Celery en app init | No; `exam_core/__init__.py` vacío |

## Tareas detectadas

### debug_task

| Field | Assessment |
|---|---|
| TASK_NAME | `exam_core.celery.debug_task` |
| SOURCE_FILE | `exam_core/celery.py:20-22` |
| TRIGGER | Ninguno encontrado |
| PURPOSE | Imprimir el request de Celery; scaffold generado |
| EXPECTED_DURATION | Milisegundos |
| CPU_INTENSIVE | No |
| IO_INTENSIVE | No significativo |
| EXTERNAL_API | No |
| REQUIRES_RETRY | No |
| REQUIRES_SCHEDULING | No |
| REQUIRES_PARALLEL_EXECUTION | No |
| USER_WAITS_FOR_RESULT | No consumidor |
| CAN_BE_SYNCHRONOUS | Sí, pero no tiene valor funcional |
| BACKGROUND_EXECUTION_NEEDED | No |
| CELERY_SPECIFIC_FEATURE_REQUIRED | No |
| CLASSIFICATION | H — unnecessary/dead |
| RECOMMENDED_IMPLEMENTATION | Eliminar después de characterization/search externo; no reemplazar |

## Operaciones que parecen largas pero no son tareas Celery actuales

### Captura y persistencia de JPEG

| Field | Assessment |
|---|---|
| Trigger | XHR durante examen |
| Duration | Desconocida; decode JPEG + filesystem + insert |
| CPU/IO | CPU y IO moderados, tamaño no limitado |
| Retry | No automático: repetir puede duplicar muestra |
| User waits | Sí; galería espera URL |
| Class | A síncrona por ahora |
| Recommendation | Mantener síncrona, imponer límites, operación idempotente y medir p95 |

### Generación y persistencia de PDF

| Field | Assessment |
|---|---|
| Trigger | Guardar diagnóstico/selección |
| Duration | Desconocida; HTML+imágenes+filesystem |
| CPU/IO | Ambas |
| Retry | Deseable solo si idempotente |
| User waits | El view descarta la respuesta PDF y redirige; no necesita bloquear |
| Class | B background simple candidata, no demostrada |
| Recommendation | Primero servicio idempotente síncrono y métricas. Mover a background solo si SLO/tamaño lo requiere |

### Limpieza/reconciliación de archivos

No existe. Futuramente sería un management command/job programado y auditable, no necesariamente un queue worker.

## Celery verdict

**CELERY VERDICT: NOT CURRENTLY USED**

Celery no debe mantenerse por inercia. No hay tareas de negocio, broker, worker, schedule, result backend ni dependencia instalada. La única tarea es el scaffold de debug.

## Redis verdict

**REDIS VERDICT: NOT USED**

No aparece en código, configuración ni dependencias. No debe agregarse para cache, sessions o tasks sin una necesidad medida.

## Estrategia recomendada

**Needed now:**

1. Servicios síncronos idempotentes para captura y reporte.
2. Métricas de duración, bytes, errores y reintentos manuales.
3. Separar el contrato `ReportGenerator`/`Storage` de la request.
4. Management commands para reconciliación o mantenimiento ocasional.

**Prepare for later:**

- interfaz de background jobs que acepte IDs, nunca objetos/PHI serializados;
- enqueue después de commit;
- idempotency key, estados y retry policy;
- un worker/queue durable solo si PDF, notificaciones o integración externa superan SLO.

**Do not add yet:** Celery, Redis, RabbitMQ, Kafka, beat, workers GPU o un microservicio.

Django 6.0 introdujo un Tasks framework, pero solo define/enqueuea: producción todavía necesita backend y worker externos. Además, el target recomendado es 5.2 LTS. Revaluar en Django 6.2 LTS o elegir RQ/Dramatiq/Celery/cloud jobs según requisitos reales, no antes. Fuente: [Django Tasks framework](https://docs.djangoproject.com/en/6.0/topics/tasks/).
