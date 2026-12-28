"""A tiny fake order system. No AI in here: plain functions the agent will call."""
ORDERS = {
    "A100": {"item": "Mechanical keyboard", "total": 89.0, "status": "delivered", "refunded": 0.0},
    "A101": {"item": "USB-C hub", "total": 35.0, "status": "in transit", "refunded": 0.0},
}


def get_order(order_id: str) -> dict:
    if order_id not in ORDERS:
        raise ValueError(f"No order {order_id}. Order ids look like A100.")
    return {"order_id": order_id, **ORDERS[order_id]}


def refund_order(order_id: str, amount: float) -> dict:
    order = get_order(order_id)
    # The rules live in code. A prompt can ask nicely, only code can guarantee.
    if order["status"] != "delivered":
        raise ValueError(f"Order {order_id} is {order['status']}; only delivered orders can be refunded.")
    if not 0 < amount <= order["total"] - order["refunded"]:
        raise ValueError(f"Refund must be above 0 and at most {order['total'] - order['refunded']}.")
    ORDERS[order_id]["refunded"] += amount
    return get_order(order_id)
