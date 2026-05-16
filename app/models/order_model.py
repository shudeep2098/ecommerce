from beanie import Document
from datetime import datetime
from typing import List
from app.models.cart_model import CartItem

class Order(Document):
    user_phone: str
    items: List[CartItem]
    total: float
    status: str = "placed"
    payment_status: str = "paid"
    created_at: datetime = datetime.utcnow()
