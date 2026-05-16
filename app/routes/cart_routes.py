from fastapi import APIRouter, Depends

from app.schemas.cart_schema import AddToCart
from app.services.cart_service import add_to_cart, get_cart

from app.middleware.auth_middleware import get_current_user


router = APIRouter(
    prefix="/cart",
    tags=["Cart"]
)


# protected route
@router.post("/add")
async def add_item(
    data: AddToCart,
    user=Depends(get_current_user)
):

    return await add_to_cart(data)


# protected route
@router.get("/{user_phone}")
async def fetch_cart(
    user_phone: str,
    user=Depends(get_current_user)
):

    return await get_cart(user_phone)