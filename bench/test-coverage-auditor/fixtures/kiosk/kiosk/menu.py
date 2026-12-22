"""What the cafe sells."""

from dataclasses import dataclass
from typing import Dict, List, Set

HOT_DRINK = "hot drink"
COLD_DRINK = "cold drink"
PASTRY = "pastry"
LUNCH = "lunch"


@dataclass(frozen=True)
class Item:
    name: str
    kind: str
    prices: Dict[str, int]

    @property
    def is_drink(self) -> bool:
        return self.kind in (HOT_DRINK, COLD_DRINK)


ITEMS = [
    Item("Americano", HOT_DRINK, {"small": 300, "large": 360}),
    Item("Latte", HOT_DRINK, {"small": 380, "large": 450}),
    Item("Tea", HOT_DRINK, {"small": 250, "large": 290}),
    Item("Iced coffee", COLD_DRINK, {"regular": 420}),
    Item("Lemonade", COLD_DRINK, {"regular": 340}),
    Item("Croissant", PASTRY, {"regular": 310}),
    Item("Cinnamon roll", PASTRY, {"regular": 375}),
    Item("Toastie", LUNCH, {"regular": 690}),
]


class Menu:
    def __init__(self, items: List[Item]) -> None:
        self._items = {item.name: item for item in items}
        self._sold_out: Set[str] = set()

    def item(self, name: str) -> Item:
        return self._items[name]

    def on_sale(self, kind: str) -> List[Item]:
        """The items of one kind to show on the screen, in menu order."""
        return [item for item in self._items.values()
                if item.kind == kind and item.name not in self._sold_out]

    def is_sold_out(self, name: str) -> bool:
        return name in self._sold_out

    def mark_sold_out(self, name: str) -> None:
        self._sold_out.add(name)

    def mark_back_on_sale(self, name: str) -> None:
        self._sold_out.discard(name)
