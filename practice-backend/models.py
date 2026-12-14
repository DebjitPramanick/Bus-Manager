from typing import Generic, TypeVar

from pydantic import BaseModel, Field

T = TypeVar("T")

class ProductBase(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    price: int = Field(gt=0)
    stock: int = Field(ge=0)

class Product(ProductBase):
    id: int

class APIResponse(BaseModel, Generic[T]):
    data: T
    message: str | None = None