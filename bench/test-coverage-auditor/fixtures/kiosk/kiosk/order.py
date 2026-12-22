"""The order a customer is building."""

from dataclasses import dataclass
from typing import List, Tuple

from kiosk.menu import Item, Menu
from kiosk.options import Option, choose


@dataclass
class Line:
    item: Item
    size: str
    options: Tuple[Option, ...]
    quantity: int

    @property
    def unit_cents(self) -> int:
        return self.item.prices[self.size] + sum(option.cents for option in self.options)

    @property
    def cents(self) -> int:
        return self.unit_cents * self.quantity


class Order:
    def __init__(self, menu: Menu) -> None:
        self._menu = menu
        self.lines: List[Line] = []

    @property
    def subtotal_cents(self) -> int:
        return sum(line.cents for line in self.lines)

    def add(self, name: str, size: str = "regular", options: Tuple[str, ...] = (), quantity: int = 1) -> Line:
        """Adds an item, or more of it when the same choice is already in the order."""
        item = self._menu.item(name)
        chosen = choose(item, options)
        for line in self.lines:
            if (line.item, line.size, line.options) == (item, size, chosen):
                line.quantity += quantity
                return line
        line = Line(item, size, chosen, quantity)
        self.lines.append(line)
        return line

    def set_quantity(self, line: Line, quantity: int) -> None:
        """Changes how many of a line the customer wants; none takes the line off."""
        if quantity == 0:
            self.lines.remove(line)
        else:
            line.quantity = quantity
