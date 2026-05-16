from pydantic import BaseModel

class PlaceOrderRequest(BaseModel):
    user_phone: str