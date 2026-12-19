from pydantic import BaseModel, Field, StrictInt


class SupplierBase(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: str = Field(min_length=11, max_length=40)

class SupplierResponse(SupplierBase):
    id: StrictInt

    model_config = {
        "from_attributes": True
    }