"""Unsafe retry creating duplicate orders after a post-write timeout."""

ORDERS = []


def server_create_order(item, attempt):
    order = {"id": len(ORDERS) + 1, "item": item}
    ORDERS.append(order)
    if attempt == 1:
        # Order was created, but response timed out before reaching client!
        raise TimeoutError("Response timed out")
    return order


def submit_order_with_retry(item, max_attempts=2):
    for attempt in range(1, max_attempts + 1):
        try:
            return server_create_order(item, attempt)
        except TimeoutError:
            if attempt == max_attempts:
                raise


if __name__ == "__main__":
    result = submit_order_with_retry("Mechanical Keyboard")
    print("Returned:", result)
    print("Total orders in DB (should be 1!):", len(ORDERS), ORDERS)
