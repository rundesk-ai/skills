import json
from pathlib import Path

from . import actions
from .models import DeskError, Line, Sailing

PLANS = Path(__file__).parent.parent / "data" / "alerts.json"


def raise_alert(line: Line, sailing: Sailing, kind: str) -> list[str]:
    """Carries out the harbor office's plan for `kind` and returns the messages to send."""
    plans = json.loads(PLANS.read_text(encoding="utf-8"))
    if kind not in plans:
        raise DeskError(f"no plan for {kind!r}, only for {', '.join(plans)}")
    if sailing.status == "cancelled":
        raise DeskError(f"the {sailing.departs:%H:%M} is cancelled already")
    messages = []
    for name in plans[kind]:
        messages += getattr(actions, name)(line, sailing)
    return messages
