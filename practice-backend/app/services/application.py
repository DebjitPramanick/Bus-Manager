from contextlib import asynccontextmanager
from fastapi import Depends, FastAPI
from ..routes.product_routes import router as products_router
from ..routes.supplier_routes import router as suppliers_router
from ..utils.validation import validate_request
from ..config import app_config
from fastapi.middleware.cors import CORSMiddleware
from ..utils.exception import custom_app_exception, AppException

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
    app.include_router(prefix="/api", router=suppliers_router, tags=["Suppliers"], dependencies=[Depends(validate_request)])

    # "dependencies" are used to communicate that, this specific router depends on something. (middleware)

    app.add_middleware( # Adding CORS middleware to the FAST API app
        CORSMiddleware,
            allow_origins=[
                "http://localhost:3000"
            ],
            allow_headers=["*"], # Specifies which request headers the browser is allowed to send
            allow_methods=["*"], # Specifies which HTTP methods are permitted for cross-origin requests
            allow_credentials=True # For credentialed CORS requests, browsers require a specific allowed origin rather than a wildcard origin
        
    )

    app.add_exception_handler(
        AppException,
        custom_app_exception
    )

    return app