from app.models.cart_model import Cart, CartItem
from app.models.product_model import Product

# Add to cart function
async def add_to_cart(data):

    # Product validation
    product = await Product.get(data.product_id)

    if not product:
        return {
            "success": False,
            "message": "Product not found"
        }

    # Stock check
    if product.quantity < data.quantity:
        return {
            "success": False,
            "message": "Insufficient stock"
        }

    # Cart creation per user
    cart = await Cart.find_one(Cart.user_phone == data.user_phone)

    if not cart:
        cart = Cart(user_phone=data.user_phone, items=[], total=0)

    # Quantity update (if product already exists in cart)
    item_found = False

    for item in cart.items:

        if item.product_id == str(product.id):

            item.quantity += data.quantity
            item_found = True
            break

    # If not found → add new item
    if not item_found:

        cart.items.append(CartItem(
            product_id=str(product.id),
            name=product.name,
            price=product.price,
            quantity=data.quantity
        ))

    # Total calculation
    total = 0

    for item in cart.items:
        total += item.price * item.quantity

    cart.total = total

    # Save cart to MongoDB
    await cart.save()

    return {
        "success": True,
        "message": "Product added to cart successfully",
        "data": {
            "user_phone": cart.user_phone,
            "items": cart.items,
            "total": cart.total
        }
    }

# Get cart
async def get_cart(user_phone):

    cart = await Cart.find_one(Cart.user_phone == user_phone)

    if not cart:
        return {
            "success": True,
            "message": "Cart is empty",
            "data": {
                "items": [],
                "total": 0
            }
        }

    return {
        "success": True,
        "data": {
            "user_phone": cart.user_phone,
            "items": cart.items,
            "total": cart.total
        }
    }