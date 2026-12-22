from . import catalog
from .models import Customer
from .money import percent_of

LOYALTY_BP = 1_000
FREE_DELIVERY_FROM = 50_00

# Delivery fee by the first half of the postcode. An area that is not here is not served.
AREA_FEES = {
    "BS1": 3_95,
    "BS2": 3_95,
    "BS3": 4_95,
    "BS5": 4_95,
    "BS6": 4_95,
    "BS7": 5_95,
    "BS8": 4_95,
    "BS16": 7_50,
}


class NotServed(Exception):
    pass


def goods_total(basket: dict[str, int]) -> int:
    """The price of a basket ({sku: quantity}) before any discount."""
    return sum(catalog.find(sku).price * quantity for sku, quantity in basket.items())


def loyalty_discount(customer: Customer, goods: int) -> int:
    return percent_of(goods, LOYALTY_BP) if customer.is_loyal else 0


def _delivery_area(postcode: str) -> str:
    compact = "".join(postcode.split()).upper()
    return compact[:-3]


def delivery_fee(discounted_goods: int, postcode: str) -> int:
    area = _delivery_area(postcode)
    if area not in AREA_FEES:
        raise NotServed(f"we do not deliver to {postcode}")
    return 0 if discounted_goods >= FREE_DELIVERY_FROM else AREA_FEES[area]


def total(customer: Customer, basket: dict[str, int], postcode: str) -> int:
    """What the customer pays at checkout, delivery included."""
    goods = goods_total(basket)
    goods -= loyalty_discount(customer, goods)
    return goods + delivery_fee(goods, postcode)
