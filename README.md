# Solución de la prueba técnica

Este repositorio contiene una solución completa para el desafío de programación: modelo de datos en MySQL, scripts SQL, ETL en Python con pandas, API REST con FastAPI, orquestación con Docker Compose y un proyecto fuente de Power BI para el análisis final.

## Ruta rápida

1. Copiar el archivo de entorno.
2. Iniciar el stack completo con Docker Compose.
3. Abrir la API, Swagger UI y el dashboard de Power BI para validar el resultado.

```bash
cp .env.example .env
docker compose up --build
```

Resultado esperado:
- base de datos fuente inicializada con esquema y datos semilla
- base de datos destino creada y cargada por el ETL
- API disponible en `http://localhost:8000`
- Swagger UI disponible en `http://localhost:8000/docs`
- fuente del dashboard de Power BI disponible en `docs/dashboard/dashboard.pbip`

## Resumen de arquitectura

| Capa | Propósito |
|-------|---------|
| MySQL fuente | Almacena los datos originales del desafío y los artefactos SQL |
| ETL | Extrae `clientes`, `productos` y `ventas`, y los carga en la base de datos destino |
| MySQL destino | Funciona como salida del ETL y fuente de reportes |
| API | Expone las ventas totales por categoría mediante un endpoint REST |
| Dashboard de Power BI | Visualiza ventas por categoría, categorías por mes y cliente con mayor compra |
| Docker Compose | Estandariza la ejecución local para evaluadores |

## Estructura del proyecto

```text
.
├── api/
├── docs/
│   └── dashboard/
├── etl/
├── sql/
├── DECISIONS.md
├── README.md
└── docker-compose.yml
```

## Entregables SQL

| Archivo | Responsabilidad |
|------|----------------|
| `sql/01_schema.sql` | Crea `clientes`, `productos` y `ventas` |
| `sql/02_seed.sql` | Inserta el dataset inicial del desafío |
| `sql/03_queries_and_view.sql` | Contiene las consultas SQL requeridas y la vista de resumen por cliente |

## Endpoints de la API

| Método | Ruta | Descripción |
|--------|------|-------------|
| `GET` | `/api/v1/health` | Verificación básica de salud |
| `GET` | `/api/v1/sales/by-category` | Devuelve el monto total de ventas agrupado por categoría |

Respuesta de ejemplo:

```json
[
  {
    "category": "Electrónica",
    "total_sales": 6000.0
  },
  {
    "category": "Hogar",
    "total_sales": 2450.0
  },
  {
    "category": "Ropa",
    "total_sales": 400.0
  }
]
```

## Dashboard de Power BI

El dashboard se almacena como Power BI Project (`.pbip`) para que sus definiciones de reporte y modelo semántico puedan revisarse en control de versiones.

| Requisito del PDF | Evidencia en el dashboard |
|-----------------|--------------------|
| Gráfico de ventas por categoría | `bar_categoria` usa `productos.categoria` y la medida `Ingresos Totales` |
| Categorías por mes | `line_tiempo` usa `ventas.fecha_venta`, `productos.categoria` e `Ingresos Totales` |
| Cliente con mayor compra | `card_unidades` muestra `Top Cliente Nombre`; `card_ticket` muestra `Ingresos Top Cliente` |

Abrir `docs/dashboard/dashboard.pbip` con Power BI Desktop. El modelo semántico importa desde la base de datos destino de Docker en `localhost:3308`, base `target_db`.

## Comportamiento del ETL

- lee la configuración desde `etl/config.yml`
- extrae las tres tablas fuente con `pandas`
- asegura que el esquema destino exista antes de cargar
- realiza una recarga completa en la base de datos destino

## Variables de entorno

Usar `.env.example` como plantilla base.

| Variable | Propósito |
|----------|---------|
| `MYSQL_ROOT_PASSWORD` | Contraseña root de MySQL para ambos contenedores |
| `DB_APP_USERNAME` | Usuario de base de datos de la aplicación |
| `DB_APP_PASSWORD` | Contraseña de base de datos de la aplicación |
| `SOURCE_DB_NAME` | Nombre de la base de datos fuente |
| `TARGET_DB_NAME` | Nombre de la base de datos destino |
| `API_DB_*` | Configuración de conexión de la API a la base de datos destino |

## Checklist de verificación

- [ ] Docker Compose inicia todos los servicios sin configuración manual
- [ ] La base de datos fuente contiene tablas y datos semilla
- [ ] El ETL carga la base de datos destino
- [ ] `GET /api/v1/sales/by-category` devuelve totales agrupados
- [ ] Swagger UI está accesible
- [ ] `docs/dashboard/dashboard.pbip` abre en Power BI Desktop y conecta con `target_db`
- [ ] El dashboard incluye visuales de ventas por categoría, categorías en el tiempo y cliente principal

## Siguiente paso

Revisar `DECISIONS.md` para entender el razonamiento detrás de las principales decisiones de arquitectura e implementación.
