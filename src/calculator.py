def calculate_discount(price: float, rate: float) -> float:
    return price * (1 - rate)


def calculate_total(price: float, quantity: int) -> float:
    if quantity < 0:
        raise ValueError("Quantity must be non-negative")
    return price * quantity
