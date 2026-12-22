"""The ways a customer can change a drink."""

from dataclasses import dataclass
from typing import Tuple

from kiosk.menu import Item

MILK = "milk"
SYRUP = "syrup"
SHOT = "shot"
MOST_SYRUPS = 3


@dataclass(frozen=True)
class Option:
    name: str
    kind: str
    cents: int


OPTIONS = {
    option.name: option
    for option in [
        Option("whole milk", MILK, 0),
        Option("oat milk", MILK, 60),
        Option("almond milk", MILK, 70),
        Option("vanilla", SYRUP, 50),
        Option("caramel", SYRUP, 50),
        Option("hazelnut", SYRUP, 50),
        Option("extra shot", SHOT, 90),
    ]
}


class NotAllowed(Exception):
    """These options do not go together; the message is shown on the screen."""


def choose(item: Item, names: Tuple[str, ...]) -> Tuple[Option, ...]:
    """The options for one item, checked against the cafe's rules."""
    options = tuple(OPTIONS[name] for name in names)
    if options and not item.is_drink:
        raise NotAllowed(f"{item.name} has no options.")
    if _count(options, MILK) > 1:
        raise NotAllowed("Please choose one milk.")
    if _count(options, SYRUP) > MOST_SYRUPS:
        raise NotAllowed(f"Please choose at most {MOST_SYRUPS} syrups.")
    return options


def _count(options: Tuple[Option, ...], kind: str) -> int:
    return sum(option.kind == kind for option in options)
