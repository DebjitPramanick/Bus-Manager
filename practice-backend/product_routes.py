from fastapi import APIRouter, HTTPException, Query, status
from models import APIResponse, Product, ProductBase
from db import products, PRODUCT_CREATION_ID

router = APIRouter()

@router.get("/products", response_model=APIResponse[list[Product]], status_code=status.HTTP_200_OK)
def get_products():
    products_list = list(products.values())
    return APIResponse(data=products_list)

@router.post("/products", response_model=APIResponse[Product], status_code=status.HTTP_201_CREATED)
def create_products(product: ProductBase):
    global PRODUCT_CREATION_ID 

    new_product = {
        "id": PRODUCT_CREATION_ID,
        **product.model_dump() # Here ** is dict unpackaging operator
    }

    products[PRODUCT_CREATION_ID] = new_product

    PRODUCT_CREATION_ID = PRODUCT_CREATION_ID+1

    return APIResponse(
        data=new_product,
        message="Product created successfully."
    )

@router.get(f"/products/{id}", response_model=APIResponse[Product], status_code=status.HTTP_200_OK)
def get_product(product_id: int):

    if product_id not in products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    product = products[product_id]

    return APIResponse(data=product)

@router.delete(f"/products/{id}", response_model=APIResponse[Product], status_code=status.HTTP_200_OK)
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )

    product = products[product_id]
    
    del product[product_id]

    return APIResponse(data=product, message="Product deleted successfully.")

@router.get("/products/search", response_model=APIResponse[list[Product]], status_code=status.HTTP_200_OK)
def search_products(query: str = "", page: int = Query(default=1, ge=1)):
    product_list = list(products.values())

    filtered_list = [product for product in product_list if query.lower() in product["name"].lower()]
    print(page)

    return APIResponse(data=filtered_list)