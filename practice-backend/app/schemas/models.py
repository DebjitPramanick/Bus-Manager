from enum import Enum
from typing import Generic, TypeVar
from pydantic import BaseModel, Field, StrictInt, field_validator, model_validator

T = TypeVar("T")

class ErrorCode(Enum):
    PRODUCT_NOT_FOUND = "PRODUCT_NOT_FOUND"
    INSUFFICIENT_STOCK = "INSUFFICIENT_STOCK"

class SupplierBase(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=11, max_length=40)

class Supplier(SupplierBase):
    id: StrictInt

class ProductValidation(BaseModel):
    @field_validator("name", mode="after", check_fields=False) # Custom field validator (mode decides when the validation will run)
    @classmethod
    def validate_name(cls, value: str | None):
        if value is None:
            return value

        if not value.strip():
            raise ValueError("Name is invalid.")

        return value.strip()

    @model_validator(mode="after")
    def validate_discounted_price(self):
        price = getattr(self, "price", None)
        discounted_price = getattr(self, "discounted_price", None)

        if (
            discounted_price is not None
            and price is not None
            and discounted_price >= price
        ):
            raise ValueError("Discount price must be lower than original price")

        return self

class ProductBase(ProductValidation):
    name: str = Field(min_length=2, max_length=100)
    price: int = Field(gt=0)
    stock: int = Field(ge=0)
    discounted_price: int | None = Field(gt=0, default=None)
    supplier: Supplier | None = None # Nested model

class Product(ProductBase):
    # model_config = ConfigDict(strict=True) # Use this for strict model validation

    id: StrictInt # Strict type validation

class ProductUpdate(ProductValidation):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    price: int | None = Field(default=None, gt=0)
    stock: int | None = Field(default=None, ge=0)
    discounted_price: int | None = Field(default=None, gt=0)
    supplier: Supplier | None = None

class APIResponse(BaseModel, Generic[T]):
    data: T
    message: str | None = None
    error_code: ErrorCode | None = None

class Collections(BaseModel):
    products: dict[int, Product] = Field(default_factory=dict)