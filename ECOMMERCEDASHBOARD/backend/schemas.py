from pydantic import BaseModel, Field
from datetime import date


class SaleCreate(BaseModel):
    product_name: str = Field(min_length=2)
    category: str = Field(min_length=3)
    price: float = Field(gt=0)
    quantity: int = Field(gt=0)
    sale_date: date


class SaleResponse(SaleCreate):
    id: int

    class Config:
        from_attributes = True
