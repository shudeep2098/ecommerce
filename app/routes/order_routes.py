from fastapi import APIRouter, Depends

from app.services.order_service import (
    place_order,
    get_order,
    get_user_orders
)

from app.schemas.order_schema import PlaceOrderRequest

from app.middleware.auth_middleware import get_current_user


router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


# protected route
@router.post("/place")
async def create_order(
    data: PlaceOrderRequest,
    user=Depends(get_current_user)
):

    return await place_order(data.user_phone)


# protected route
@router.get("/{order_id}")
async def fetch_order(
    order_id: str,
    user=Depends(get_current_user)
):

    return await get_order(order_id)


# protected route
@router.get("/user/{user_phone}")
async def user_orders(
    user_phone: str,
    user=Depends(get_current_user)
):

    return await get_user_orders(user_phone)