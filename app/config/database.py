from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.config.settings import MONGO_URL, DATABASE_NAME

from app.models.user_model import User
from app.models.otp_model import OTP
from app.models.product_model import Product
from app.models.cart_model import Cart
from app.models.order_model import Order


client = AsyncIOMotorClient(MONGO_URL)

async def init_db():
    await init_beanie(
        database=client[DATABASE_NAME],
        document_models=[User, OTP, Product, Cart, Order]
    )