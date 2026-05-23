from fastapi import FastAPI
from sqlalchemy import text

from database import engine
from schemas import SalesByCategoryResponse

app = FastAPI(
    title="Technical Test API",
    version="1.0.0",
    description="REST API for sales reporting over the ETL target database.",
)


@app.get("/api/v1/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/v1/sales/by-category", response_model=list[SalesByCategoryResponse])
def get_sales_by_category() -> list[SalesByCategoryResponse]:
    query = text(
        """
        SELECT
            p.categoria AS category,
            SUM(v.cantidad * p.precio) AS total_sales
        FROM ventas v
        INNER JOIN productos p
            ON v.id_producto = p.id_producto
        GROUP BY p.categoria
        ORDER BY p.categoria
        """
    )

    with engine.connect() as connection:
        rows = connection.execute(query).mappings().all()

    return [SalesByCategoryResponse(**row) for row in rows]
