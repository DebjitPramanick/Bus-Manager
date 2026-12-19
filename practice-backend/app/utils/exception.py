
from fastapi import Request
from ..schemas.response import APIResponse, ErrorCode

class AppException(Exception):
    def __init__(
        self,
        message: str,
        error_code: str
    ):
        self.message = message
        self.error_code = error_code

        super().__init__(message)

class ProductNotFoundException(AppException):

    def __init__(self, product_id: int):
        super().__init__(
            message=f"Product {product_id} not found",
            error_code=ErrorCode.PRODUCT_NOT_FOUND
        )

class InsufficientStockException(AppException):

    def __init__(self, product_id: int):
        super().__init__(
            message=f"Insufficient stock for product {product_id}",
            error_code=ErrorCode.INSUFFICIENT_STOCK
        )

class SupplierNotFoundException(AppException):

    def __init__(self, supplier_id: int):
        super().__init__(
            message=f"Supplier {supplier_id} not found",
            error_code=ErrorCode.SUPPLIER_NOT_FOUND
        )

def custom_app_exception(request: Request, exc: ProductNotFoundException):
    return APIResponse(
        message=str(exc),
        error_code=ErrorCode.PRODUCT_NOT_FOUND
    )