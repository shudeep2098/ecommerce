from beanie import Document
from pydantic import BaseModel  
from typing import List

class CartItem(BaseModel): 
    product_id: str
    name: str
    price: float
    quantity: int

class Cart(Document):
    user_phone: str
    items: List[CartItem] = []
    total: float = 0
