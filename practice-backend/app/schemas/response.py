from enum import Enum
from typing import Generic, TypeVar
from pydantic import BaseModel, Field

T = TypeVar("T")

class ErrorCode(Enum):
    PRODUCT_NOT_FOUND = "PRODUCT_NOT_FOUND"
    INSUFFICIENT_STOCK = "INSUFFICIENT_STOCK"
    SUPPLIER_NOT_FOUND = "SUPPLIER_NOT_FOUND"


class APIResponse(BaseModel, Generic[T]):
    data: T
    message: str | None = None
    error_code: ErrorCode | None = None