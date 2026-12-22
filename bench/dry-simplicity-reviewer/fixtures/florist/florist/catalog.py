from dataclasses import dataclass


@dataclass(frozen=True)
class Bouquet:
    sku: str
    name: str
    price: int
    stems: dict[str, int]


BOUQUETS = {
    bouquet.sku: bouquet
    for bouquet in (
        Bouquet("posy", "Little posy", 18_00, {"spray rose": 3, "wax flower": 2}),
        Bouquet("meadow", "Meadow", 26_00, {"cornflower": 6, "daisy": 8, "grass": 5}),
        Bouquet("dozen", "A dozen roses", 42_00, {"red rose": 12, "eucalyptus": 3}),
        Bouquet("lily", "White lilies", 34_00, {"lily": 5, "eucalyptus": 4}),
        Bouquet("grand", "The grand", 75_00, {"red rose": 10, "lily": 5, "peony": 6, "grass": 4}),
    )
}


class UnknownBouquet(Exception):
    pass


def find(sku: str) -> Bouquet:
    try:
        return BOUQUETS[sku]
    except KeyError:
        raise UnknownBouquet(sku) from None


def basket_lines(basket: dict[str, int]) -> str:
    return "\n".join(f"  {quantity} x {find(sku).name}" for sku, quantity in basket.items())
