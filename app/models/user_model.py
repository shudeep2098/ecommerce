from beanie import Document
from datetime import datetime

class User(Document):
    phone: str
    is_verified: bool = False
    created_at: datetime = datetime.utcnow()