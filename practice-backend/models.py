from typing import Generic, TypeVar

from pydantic import BaseModel, ConfigDict, Field, StrictInt, field_validator, model_validator

T = TypeVar("T")

class SupplierBase(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=11, max_length=40)

class Supplier(SupplierBase):
    id: StrictInt

class ProductBase(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    price: int = Field(gt=0)
    stock: int = Field(ge=0)
    discounted_price: int | None = Field(gt=0, default=None)
    supplier: Supplier | None = None # Nested model

    @field_validator("name", mode="after") # Custom field validator (mode decides when the validation will run)
    @classmethod
    def validate_name(cls, value):
        if not value.strip():
            raise ValueError("Name is invalid.")

        return value.strip()

    @model_validator(mode="after")
    def validate_discounted_price(self):
        if (
            self.discounted_price is not None
            and self.price is not None
            and self.discounted_price >= self.price
        ): 
            raise ValueError("Discount price must be lower than original price")

        return self
        
class Product(ProductBase):
    # model_config = ConfigDict(strict=True) # Use this for strict model validation

    id: StrictInt # Strict type validation

class ProductUpdate(ProductBase):
    name: str | None = None
    price: int | None = None
    stock: int | None = None
    discounted_price: int | None = None
    supplier: Supplier | None = None

class APIResponse(BaseModel, Generic[T]):
    data: T
    message: str | None = None

class Collections(BaseModel):
    products: dict[int, Product] = Field(default_factory=dict)