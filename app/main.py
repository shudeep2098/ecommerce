from fastapi import FastAPI

from app.config.database import init_db

from app.routes.auth_routes import router as auth_router
from app.routes.product_routes import router as product_router
from app.routes.cart_routes import router as cart_router
from app.routes.order_routes import router as order_router


app = FastAPI()


@app.on_event("startup")
async def startup():
    await init_db()


app.include_router(auth_router)
app.include_router(product_router)
app.include_router(cart_router)
app.include_router(order_router)


@app.get("/")
def home():
    return {"message": "Ecommerce Backend Running"}