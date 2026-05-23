# Technical Test Solution

This repository contains a complete solution for the programming challenge: MySQL data model, SQL scripts, a Python ETL with pandas, a FastAPI REST API, and Docker Compose orchestration for reproducible execution.

## Quick path

1. Copy the environment file.
2. Start the full stack with Docker Compose.
3. Open the API and Swagger UI to validate the result.

```bash
cp .env.example .env
docker compose up --build
```

Expected result:
- source database initialized with schema and seed data
- target database created and loaded by the ETL
- API available at `http://localhost:8000`
- Swagger UI available at `http://localhost:8000/docs`

## Architecture overview

| Layer | Purpose |
|-------|---------|
| MySQL source | Stores the original challenge data and SQL artifacts |
| ETL | Extracts `clientes`, `productos`, and `ventas` and loads them into the target database |
| MySQL target | Serves as the ETL output and reporting source |
| API | Exposes total sales by category through a REST endpoint |
| Docker Compose | Standardizes local execution for evaluators |

## Project structure

```text
.
├── api/
├── docs/
├── etl/
├── sql/
├── DECISIONS.md
├── README.md
└── docker-compose.yml
```

## SQL deliverables

| File | Responsibility |
|------|----------------|
| `sql/01_schema.sql` | Creates `clientes`, `productos`, and `ventas` |
| `sql/02_seed.sql` | Inserts the initial challenge dataset |
| `sql/03_queries_and_view.sql` | Contains the required SQL queries and customer summary view |

## API endpoints

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/api/v1/health` | Basic health check |
| `GET` | `/api/v1/sales/by-category` | Returns total sales amount grouped by category |

Example response:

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

## ETL behavior

- reads configuration from `etl/config.yml`
- extracts the three source tables with `pandas`
- ensures the target schema exists before loading
- performs a full refresh in the target database

## Environment variables

Use `.env.example` as the base template.

| Variable | Purpose |
|----------|---------|
| `MYSQL_ROOT_PASSWORD` | MySQL root password for both containers |
| `DB_APP_USERNAME` | Application database user |
| `DB_APP_PASSWORD` | Application database password |
| `SOURCE_DB_NAME` | Source database name |
| `TARGET_DB_NAME` | Target database name |
| `API_DB_*` | API connection settings for the target database |

## Verification checklist

- [ ] Docker Compose starts all services without manual setup
- [ ] Source database contains seeded tables and data
- [ ] ETL populates the target database
- [ ] `GET /api/v1/sales/by-category` returns grouped totals
- [ ] Swagger UI is reachable

## Next step

Review `DECISIONS.md` to understand the reasoning behind the main architecture and implementation choices.
