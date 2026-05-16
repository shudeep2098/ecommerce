from app.models.cart_model import Cart
from app.models.product_model import Product
from app.models.order_model import Order

# Place order
async def place_order(user_phone):

    # Cart → Order conversion
    cart = await Cart.find_one(Cart.user_phone == user_phone)

    if not cart or len(cart.items) == 0:
        return {
            "success": False,
            "message": "Cart is empty"
        }

    # Stock reduction system
    for item in cart.items:

        product = await Product.get(item.product_id)

        if not product:
            return {
                "success": False,
                "message": f"{item.name} not found"
            }

        if product.quantity < item.quantity:
            return {
                "success": False,
                "message": f"Insufficient stock for {item.name}"
            }

    # Reduce stock
    for item in cart.items:

        product = await Product.get(item.product_id)

        product.quantity -= item.quantity

        if product.quantity == 0:
            product.available = False

        await product.save()

    # placed → packed → shipped → delivered
    # cancelled / returned
    # paid / pending / failed

    order = Order(
        user_phone=user_phone,
        items=cart.items,
        total=cart.total,
        status="placed",
        payment_status="paid"
    )

    await order.insert()

    # Clear cart
    cart.items = []
    cart.total = 0

    await cart.save()

    # Order summary 
    return {
        "success": True,
        "message": "Order placed successfully",

        "order_summary": {

            "customer_phone": user_phone,
            "products": order.items,
            "total_amount": order.total,
            "payment_status": order.payment_status,
            "order_status": order.status
        }
    }

# Get order by ID
async def get_order(order_id):

    order = await Order.get(order_id)

    if not order:
        return {
            "success": False,
            "message": "Order not found"
        }

    return {
        "success": True,
        "data": order
    }

# Get user orders
async def get_user_orders(user_phone):

    orders = await Order.find(
        Order.user_phone == user_phone
    ).to_list()

    return {
        "success": True,
        "count": len(orders),
        "data": orders
    }