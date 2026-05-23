from pydantic import BaseModel


class SalesByCategoryResponse(BaseModel):
    category: str
    total_sales: float
