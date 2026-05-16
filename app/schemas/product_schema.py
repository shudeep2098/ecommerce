from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    category: str
    price: float
    quantity: int
    seller_name: str
    available: bool = True