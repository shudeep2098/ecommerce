from fastapi import APIRouter, HTTPException

from app.schemas.product_schema import ProductCreate
from app.services.product_service import (
    create_product,
    get_product_by_id,
    get_all_products
)

router = APIRouter(prefix="/products", tags=["Products"])


# create product
@router.post("/")
async def add_product(data: ProductCreate):

    product = await create_product(data)

    return {
        "success": True,
        "message": "Product created successfully",
        "data": product
    }


# get product by id
@router.get("/{product_id}")
async def get_product(product_id: str):

    product = await get_product_by_id(product_id)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return {
        "success": True,
        "data": product
    }


# get all products (filter)
@router.get("/")
async def get_products(category: str = None, available: bool = None):

    products = await get_all_products(category, available)

    return {
        "success": True,
        "count": len(products),
        "data": products
    }