from pydantic import BaseModel

class ProductBase(BaseModel):
    name: str
    price: float

class ProductCreate(ProductBase):
    pass

class Product(BaseModel):
    id: int
    name: str
class User(BaseModel):
    username: str
    email: str

class UserInDB(User):
    is_active: bool = True

    class Config:
        from_attributes = True