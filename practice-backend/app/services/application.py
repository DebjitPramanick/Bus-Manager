from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI
from ..routes.product_routes import router as products_router
from ..utils.validation import validate_request
from ..config import app_config

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Some resources should be initialized when the application starts and released when the application shuts down.

    # Startup
    print("Application starting")

    app.state.db = "Database connection"

    yield

    # Shutdown
    print("Application shutting down")

    del app.state.db

def create_app():
    app = FastAPI(
        title=app_config.app_name,
        lifespan=lifespan, 
        debug=app_config.debug
    )

    app.include_router(prefix="/api", router=products_router, tags=["Products"], dependencies=[Depends(validate_request)])
    # "dependencies" are used to communicate that, this specific router depends on something. (middleware)

    return app