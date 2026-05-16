from pydantic import BaseModel

class AddToCart(BaseModel):
    user_phone: str
    product_id: str
    quantity: int