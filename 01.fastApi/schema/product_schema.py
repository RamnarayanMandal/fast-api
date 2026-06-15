from pydantic import BaseModel, Field, ConfigDict

class ProductCreate(BaseModel):
    name: str
    description: str
    price: float
    quantity: int


class ProductResponse(ProductCreate):
    id: str

    model_config = ConfigDict(from_attributes=True)