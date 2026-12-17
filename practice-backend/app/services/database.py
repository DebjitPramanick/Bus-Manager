from fastapi import HTTPException, status
from ..constants.data import products_data
from ..schemas.models import Product, ProductBase, Collections, ProductUpdate
from ..config import app_config
from ..utils.exception import ProductNotFoundException

products = {item["id"]: item for item in products_data}
PRODUCT_CREATION_ID = len(products_data)

class Database:
    collections: Collections
    PRODUCT_CREATION_ID: int

    def __init__(self) -> None:
        self.collections = Collections()
        self.collections.products = {int(item["id"]): Product(**item) for item in products_data}
        self.PRODUCT_CREATION_ID = len(products_data)

    def get_store(self) -> Collections:
        return self.collections

    def get_products(self) -> list[Product]:
        return list(self.collections.products.values())
    
    def find_product_by_id(self, product_id: int) -> Product | None:
        if product_id not in self.collections.products:
            # raise HTTPException(
            #     status_code=status.HTTP_404_NOT_FOUND,
            #     detail="Product not found"
            # )
            return ProductNotFoundException(product_id) # This will be handled by custom exception handler

        product = self.collections.products.get(product_id)
        return product

    def create_product(self, product: ProductBase) -> Product:
        product_id = self.PRODUCT_CREATION_ID
        new_product = Product(
            id=product_id,
            **product.model_dump() # Here ** is dict unpackaging operator
        )
        
        self.collections.products[product_id] = new_product

        self.PRODUCT_CREATION_ID += 1

        return new_product

    def update_product(self, product_id: int, product: ProductUpdate) -> Product:
        if product_id not in self.collections.products:
            # raise HTTPException(
            #     status_code=status.HTTP_404_NOT_FOUND,
            #     detail="Product not found"
            # )
            return ProductNotFoundException(product_id)

        product_updates = ProductUpdate.model_validate(product) # We could use simple ProductUpdate(product)

        existing_product = self.collections.products.get(product_id)

        if existing_product == None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        updated_product = Product(
            **existing_product.model_dump(),
            **product_updates.model_dump(exclude_none=True)
        )

        self.collections.products[product_id] = updated_product

        return updated_product

    def delete_product(self, product_id: int) -> Product | None:
        if product_id not in self.collections.products:
            # raise HTTPException(
            #     status_code=status.HTTP_404_NOT_FOUND,
            #     detail="Product not found"
            # )
            return ProductNotFoundException(product_id)

        product = self.collections.products.get(product_id)

        del self.collections.products[product_id]

        return product


database = Database()

def get_database():
    database_url = app_config.database_url
    db = database
    print("Using database connection")
    return db