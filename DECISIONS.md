# Decisiones técnicas

Este documento registra las decisiones de implementación más relevantes, por qué se tomaron y qué propósito cumplen en la solución final.

## Resumen de decisiones

| Tema | Decisión |
|-------|----------|
| Motor de base de datos | MySQL |
| Enfoque del ETL | Python + pandas |
| Estrategia de carga del ETL | Recarga completa |
| Framework de API | FastAPI |
| Fuente de datos de la API | Base de datos destino del ETL |
| Formato del dashboard | Power BI Project (`.pbip`) |
| Fuente de datos del dashboard | Base de datos destino del ETL |
| Modelo de ejecución | Orquestación con Docker Compose |
| Idioma de documentación | Español |

## 1. MySQL como motor de base de datos

**Por qué**
- configuración simple para una prueba técnica
- buena compatibilidad con herramientas de Python
- integración sencilla con Docker

**Propósito**
- mantener la capa relacional fácil de ejecutar, explicar y validar

## 2. El modelo de productos incluye `nombre`

**Por qué**
- el desafío original repite categorías con precios diferentes
- usar solo `categoria` vuelve ambiguo el mapeo de ventas

**Propósito**
- identificar cada producto con claridad
- preservar la consistencia referencial en `ventas`

## 3. Las ventas se almacenan con claves foráneas

**Por qué**
- evita duplicar valores de texto de cliente y producto en cada transacción
- mantiene el modelo suficientemente normalizado para el alcance del desafío

**Propósito**
- mejorar la integridad
- soportar joins para reportes SQL, ETL y consultas de la API

## 4. Los valores monetarios usan `DECIMAL(10,2)`

**Por qué**
- los tipos de punto flotante no son adecuados para dinero por problemas de precisión

**Propósito**
- mantener los cálculos financieros predecibles y defendibles

## 5. Los totales SQL se calculan como importe, no solo como unidades

**Por qué**
- el desafío pide ventas totales y principales compradores
- la interpretación de negocio es más sólida cuando se basa en `cantidad * precio`

**Propósito**
- entregar salidas analíticas significativas para reportes, API y dashboard

## 6. El ETL copia las mismas tres tablas a una nueva base de datos

**Por qué**
- es la interpretación más directa del requisito
- evita agregar estructuras analíticas que no fueron solicitadas explícitamente

**Propósito**
- cumplir el requisito de ETL con un flujo de datos simple y claro

## 7. El ETL usa recarga completa

**Por qué**
- el dataset es pequeño y controlado
- la lógica incremental agregaría complejidad innecesaria para este alcance

**Propósito**
- hacer que cada ejecución sea determinística y fácil de explicar

## 8. El esquema destino se crea desde el flujo ETL

**Por qué**
- el ETL no debería depender de tablas creadas previamente
- un pipeline que se prepara solo es más fácil de ejecutar para evaluadores

**Propósito**
- reducir fricción de configuración
- mejorar la reproducibilidad

## 9. La API lee desde la base de datos destino del ETL

**Por qué**
- separa las responsabilidades de movimiento de datos de las de consumo de datos
- mantiene la API desacoplada de la base de datos fuente original

**Propósito**
- alinear la arquitectura con el requisito de ETL
- crear un límite de reporting más claro

## 10. FastAPI con documentación OpenAPI automática

**Por qué**
- es liviano, rápido de implementar y naturalmente compatible con REST
- Swagger UI requiere un esfuerzo adicional mínimo

**Propósito**
- exponer el endpoint con claridad
- ayudar a evaluadores a probar la API sin herramientas adicionales

## 11. Docker Compose orquesta la solución completa

**Por qué**
- el desafío debería ejecutarse de forma consistente en otra máquina
- la configuración manual del entorno aumenta la fricción de evaluación

**Propósito**
- estandarizar la ejecución
- reducir errores relacionados con el entorno

## 12. Los commits intermedios de Git forman parte de la calidad del entregable

**Por qué**
- el historial debería mostrar progreso natural en lugar de un único volcado final

**Propósito**
- facilitar la revisión y defensa de la evolución de la solución

## 13. El dashboard de Power BI se almacena como artefacto fuente del proyecto

**Por qué**
- un `.pbip` mantiene las definiciones de reporte y modelo semántico revisables como texto
- el dashboard puede versionarse junto con el resto de la prueba técnica

**Propósito**
- documentar y entregar el análisis visual requerido sin depender solo de una exportación binaria
- hacer que la validación del dashboard sea trazable a definiciones específicas de visuales y modelo

## 14. El dashboard lee desde la base de datos destino del ETL

**Por qué**
- el destino del ETL es el límite de reporting que ya usa la API
- usar el mismo destino evita acoplar el dashboard a la base de datos fuente original

**Propósito**
- mantener alineada la analítica de la API y del dashboard
- validar el flujo de datos final de extremo a extremo: SQL fuente, ETL, base de datos destino, API y dashboard
