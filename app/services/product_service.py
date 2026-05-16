from app.models.product_model import Product


async def create_product(data):

    product = Product(**data.dict())
    await product.insert()
    return product


async def get_product_by_id(product_id):

    product = await Product.get(product_id)
    return product


async def get_all_products(category=None, available=None):

    query = {}

    if category:
        query["category"] = category

    if available is not None:
        query["available"] = available

    products = await Product.find(query).to_list()

    return products