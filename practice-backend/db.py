from data import products_data

products = {item["id"]: item for item in products_data}
PRODUCT_CREATION_ID = len(products_data)