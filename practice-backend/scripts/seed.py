from app.services.database import SessionLocal
from app.models.product import Product
from app.models.supplier import Supplier



def seed_database():
    with SessionLocal.begin() as db:
        suppliers_data = [
            {
                "name": "Apple Inc.",
                "email": "contact@apple.com"
            },
            {
                "name": "Samsung Electronics",
                "email": "contact@samsung.com"
            },
            {
                "name": "Sony Corporation",
                "email": "contact@sony.com"
            }
        ]

        suppliers = {}

        for supplier_data in suppliers_data:
            supplier = db.query(Supplier).filter_by(
                email=supplier_data["email"]
            ).first()

            if not supplier:
                supplier = Supplier(**supplier_data)
                db.add(supplier)
                db.flush()

            suppliers[supplier_data["name"]] = supplier

        products_data = [
            {
                "name": "iPhone 17",
                "price": 79999,
                "stock": 50,
                "discounted_price": 74999,
                "supplier": "Apple Inc."
            },
            {
                "name": "MacBook Air M4",
                "price": 99999,
                "stock": 25,
                "discounted_price": 94999,
                "supplier": "Apple Inc."
            },
            {
                "name": "Samsung Galaxy S25",
                "price": 79999,
                "stock": 40,
                "discounted_price": 72999,
                "supplier": "Samsung Electronics"
            },
            {
                "name": "Sony WH-1000XM6",
                "price": 29999,
                "stock": 30,
                "discounted_price": None,
                "supplier": "Sony Corporation"
            }
        ]

        for product_data in products_data:
            supplier_name = product_data.pop("supplier")
            product_data["supplier_id"] = suppliers[supplier_name].id

            existing_product = db.query(Product).filter_by(
                name=product_data["name"]
            ).first()

            if not existing_product:
                db.add(Product(**product_data))

        print("Database seeded successfully!")

if __name__ == "__main__":
    seed_database()