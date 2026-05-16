from beanie import Document

class Product(Document):
    name: str
    category: str
    price: float
    quantity: int
    seller_name: str
    available: bool = True