from fastapi import Depends, FastAPI
from product_routes import router as products_router
from utils import validate_request

app = FastAPI()

@app.get("/health")
def get_api():
    return {"message": "API is running!"}

app.include_router(prefix="/api", router=products_router, tags=["Products"], dependencies=[Depends(validate_request)])
# "dependencies" are used to communicate that, this specific router depends on something. (middleware)