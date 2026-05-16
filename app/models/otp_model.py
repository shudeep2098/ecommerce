from beanie import Document
from datetime import datetime

class OTP(Document):
    phone: str
    otp: str
    created_at: datetime = datetime.utcnow()