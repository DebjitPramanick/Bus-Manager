from fastapi import APIRouter, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from ..models.product import Product
from ..models.supplier import Supplier
from ..schemas.product import ProductResponse, ProductBase
from ..schemas.response import APIResponse
from ..services.database import db_dependency
from ..utils.exception import SupplierNotFoundException

router = APIRouter()

@router.get("/products", response_model=APIResponse[list[ProductResponse]], status_code=status.HTTP_200_OK)
def get_products(db: db_dependency):
    statement = select(Product)
    products_list = db.scalars(statement).all()
    return APIResponse(data=products_list)

@router.post("/products", response_model=APIResponse[ProductResponse], status_code=status.HTTP_201_CREATED)
def create_products(payload: ProductBase, db: db_dependency):
    supplier = db.get(Supplier, payload.supplier_id)

    if not supplier:
        raise SupplierNotFoundException(payload.supplier_id)

    new_product = Product(**payload.model_dump())

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return APIResponse(
        data=new_product,
        message="Product created successfully."
    )

# @router.get("/products/{product_id}", response_model=APIResponse[ProductResponse], status_code=status.HTTP_200_OK)
# def get_product(product_id: int, db: Database = Depends(get_database)):
#     product = db.find_product_by_id(product_id)

#     return APIResponse(data=product)

# @router.delete("/products/{product_id}", response_model=APIResponse[ProductResponse], status_code=status.HTTP_200_OK)
# def delete_product(product_id: int, db: Database = Depends(get_database)):
#     product = db.delete_product(product_id)

#     return APIResponse(data=product, message="Product deleted successfully.")

# @router.patch("/products/{product_id}", response_model=APIResponse[ProductResponse], status_code=status.HTTP_200_OK)
# def update_product(product_id: int, product: ProductUpdate, db: Database = Depends(get_database)):
#     updated_product = db.update_product(product_id, product)

#     return APIResponse(data=updated_product, message="Product updated successfully.")

# @router.get("/products/search", response_model=APIResponse[list[ProductResponse]], status_code=status.HTTP_200_OK)
# def search_products(query: str = "", page: int = Query(default=1, ge=1)):
#     product_list = list(products.values())

#     filtered_list = [product for product in product_list if query.lower() in product["name"].lower()]
#     print(page)

#     return APIResponse(data=filtered_list)
