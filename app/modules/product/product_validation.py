from pydantic import BaseModel, validator
from typing import Optional

class CreateProductSchema(BaseModel):
    name: str
    description: Optional[str] = ""
    price: Optional[float] = 0.0
    quantity: Optional[int] = 0
    category: Optional[str] = ""



    @validator('price')
    def price_must_be_positive(cls, v):
        if v is not None and v < 0:
            raise ValueError('Price must be positive')
        return v

    @validator('quantity')
    def quantity_must_be_positive(cls, v):
        if v is not None and v < 0:
            raise ValueError('Quantity must be positive')
        return v

class UpdateProductSchema(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None
    category: Optional[str] = None



    @validator('price')
    def price_must_be_positive(cls, v):
        if v is not None and v < 0:
            raise ValueError('Price must be positive')
        return v

    @validator('quantity')
    def quantity_must_be_positive(cls, v):
        if v is not None and v < 0:
            raise ValueError('Quantity must be positive')
        return v