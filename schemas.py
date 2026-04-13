from pydantic import BaseModel

class ProductBase(BaseModel):
    name: str
    price: float

class ProductCreate(ProductBase):
    pass

class Product(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True