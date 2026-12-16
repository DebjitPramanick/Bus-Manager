from fastapi import HTTPException, status
from data import products_data
from models import Product, ProductBase, Collections, ProductUpdate

products = {item["id"]: item for item in products_data}
PRODUCT_CREATION_ID = len(products_data)

class Database:
    collections: Collections
    PRODUCT_CREATION_ID: int

    def __init__(self) -> None:
        self.collections = Collections()
        self.collections.products = {item["id"]: item for item in products_data}
        self.PRODUCT_CREATION_ID = len(products_data)

    def get_store(self) -> Collections:
        return self.collections

    def get_products(self) -> list[Product]:
        return list(self.collections.products.values())
    
    def find_product_by_id(self, product_id: int) -> Product | None:
        if product_id not in self.collections.products:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        product = self.collections.products.get(product_id)
        return product

    def create_product(self, product: ProductBase) -> Product:
        product_id = self.PRODUCT_CREATION_ID
        new_product = {
            "id": product_id,
            **product.model_dump() # Here ** is dict unpackaging operator
        }

        validated_product = Product(new_product)
        
        self.collections.products[product_id] = validated_product.model_dump()

        self.PRODUCT_CREATION_ID += 1

        return new_product

    def update_product(self, product_id: int, product: ProductUpdate) -> Product:
        if product_id not in self.collections.products:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        updated_product = ProductUpdate.model_validate(product) # We could use simple ProductUpdate(product)

        product = {
            **self.collections.products.get(product_id),
            **updated_product.model_dump(exclude_none=True)
        }

        validated_product = Product(**product)

        self.collections.products[product_id] = validated_product.model_dump()

    def delete_product(self, product_id: int) -> Product:
        if product_id not in self.collections.products:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found"
            )

        product = self.collections.products.get(product_id)

        del self.collections.products[product_id]

        return product


database = Database()

def get_database():
    db = database
    print("Using database connection")
    return db