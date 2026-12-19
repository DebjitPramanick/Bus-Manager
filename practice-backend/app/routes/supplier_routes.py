
from fastapi import APIRouter, status
from sqlalchemy import select
from sqlalchemy.orm import Session
from ..schemas.supplier import SupplierResponse, SupplierBase
from ..schemas.response import APIResponse
from ..services.database import db_dependency
from ..models.supplier import Supplier

router = APIRouter()

@router.get("/suppliers", response_model=APIResponse[list[SupplierResponse]], status_code=status.HTTP_200_OK)
def create_supplier(db: db_dependency):
    suppliers_list = db.scalars(select(Supplier)).all()

    return APIResponse(
        data=suppliers_list,
    )

@router.post("/suppliers", response_model=APIResponse[SupplierResponse], status_code=status.HTTP_201_CREATED)
def create_supplier(payload: SupplierBase, db: db_dependency):
    new_supplier = Supplier(**payload.model_dump())

    db.add(new_supplier)
    db.commit()
    db.refresh(new_supplier)

    return APIResponse(
        data=new_supplier,
        message="Supplier created successfully."
    )
