from time import sleep
from fastapi import APIRouter, Depends, Query, status
from ..schemas.models import APIResponse, Product, ProductBase, ProductUpdate
from ..services.database import Database, get_database, products

router = APIRouter()

@router.get("/products", response_model=APIResponse[list[Product]], status_code=status.HTTP_200_OK)
def get_products(db: Database = Depends(get_database)):
    products_list = db.get_products()
    sleep(1)
    return APIResponse(data=products_list)

@router.post("/products", response_model=APIResponse[Product], status_code=status.HTTP_201_CREATED)
def create_products(product: ProductBase, db: Database = Depends(get_database)):
    new_product = db.create_product(product)

    return APIResponse(
        data=new_product,
        message="Product created successfully."
    )

@router.get("/products/{product_id}", response_model=APIResponse[Product], status_code=status.HTTP_200_OK)
def get_product(product_id: int, db: Database = Depends(get_database)):
    product = db.find_product_by_id(product_id)

    return APIResponse(data=product)

@router.delete("/products/{product_id}", response_model=APIResponse[Product], status_code=status.HTTP_200_OK)
def delete_product(product_id: int, db: Database = Depends(get_database)):
    product = db.delete_product(product_id)

    return APIResponse(data=product, message="Product deleted successfully.")

@router.patch("/products/{product_id}", response_model=APIResponse[Product], status_code=status.HTTP_200_OK)
def update_product(product_id: int, product: ProductUpdate, db: Database = Depends(get_database)):
    updated_product = db.update_product(product_id, product)

    return APIResponse(data=updated_product, message="Product updated successfully.")

@router.get("/products/search", response_model=APIResponse[list[Product]], status_code=status.HTTP_200_OK)
def search_products(query: str = "", page: int = Query(default=1, ge=1)):
    product_list = list(products.values())

    filtered_list = [product for product in product_list if query.lower() in product["name"].lower()]
    print(page)

    return APIResponse(data=filtered_list)
