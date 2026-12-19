from typing import Annotated
from fastapi import Depends, HTTPException, status
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from ..constants.data import products_data
from ..schemas.product import ProductResponse, ProductBase, ProductUpdate
from ..schemas.local import Collections
from ..config import app_config
from ..utils.exception import ProductNotFoundException
from ..config import app_config

products = {item["id"]: item for item in products_data}
PRODUCT_CREATION_ID = len(products_data)

# class Database:
#     collections: Collections
#     PRODUCT_CREATION_ID: int

#     def __init__(self) -> None:
#         self.collections = Collections()
#         self.collections.products = {int(item["id"]): ProductResponse(**item) for item in products_data}
#         self.PRODUCT_CREATION_ID = len(products_data)

#     def get_store(self) -> Collections:
#         return self.collections

#     def get_products(self) -> list[ProductResponse]:
#         return list(self.collections.products.values())
    
#     def find_product_by_id(self, product_id: int) -> ProductResponse | None:
#         if product_id not in self.collections.products:
#             # raise HTTPException(
#             #     status_code=status.HTTP_404_NOT_FOUND,
#             #     detail="Product not found"
#             # )
#             return ProductNotFoundException(product_id) # This will be handled by custom exception handler

#         product = self.collections.products.get(product_id)
#         return product

#     def create_product(self, product: ProductBase) -> ProductResponse:
#         product_id = self.PRODUCT_CREATION_ID
#         new_product = ProductResponse(
#             id=product_id,
#             **product.model_dump() # Here ** is dict unpackaging operator
#         )
        
#         self.collections.products[product_id] = new_product

#         self.PRODUCT_CREATION_ID += 1

#         return new_product

#     def update_product(self, product_id: int, product: ProductUpdate) -> ProductResponse:
#         if product_id not in self.collections.products:
#             # raise HTTPException(
#             #     status_code=status.HTTP_404_NOT_FOUND,
#             #     detail="Product not found"
#             # )
#             return ProductNotFoundException(product_id)

#         product_updates = ProductUpdate.model_validate(product) # We could use simple ProductUpdate(product)

#         existing_product = self.collections.products.get(product_id)

#         if existing_product == None:
#             raise HTTPException(
#                 status_code=status.HTTP_404_NOT_FOUND,
#                 detail="Product not found"
#             )

#         updated_product = ProductResponse(
#             **existing_product.model_dump(),
#             **product_updates.model_dump(exclude_none=True)
#         )

#         self.collections.products[product_id] = updated_product

#         return updated_product

#     def delete_product(self, product_id: int) -> ProductResponse | None:
#         if product_id not in self.collections.products:
#             # raise HTTPException(
#             #     status_code=status.HTTP_404_NOT_FOUND,
#             #     detail="Product not found"
#             # )
#             return ProductNotFoundException(product_id)

#         product = self.collections.products.get(product_id)

#         del self.collections.products[product_id]

#         return product


# database = Database()

engine = create_engine(app_config.database_url, pool_size=2, pool_timeout=30, pool_recycle=100)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

def get_database():
    db = SessionLocal()
    print("Using database connection")
    
    try:
        yield  db
    finally:
        db.close()

db_dependency = Annotated[Session, Depends(get_database)]