from pydantic import BaseModel, Field
from .product import ProductResponse


class Collections(BaseModel):
    products: dict[int, ProductResponse] = Field(default_factory=dict)