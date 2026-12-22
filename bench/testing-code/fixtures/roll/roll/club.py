from typing import Dict, List


class Club:
    def __init__(self):
        self._members: Dict[str, Dict] = {}

    @property
    def size(self) -> int:
        return len(self._members)

    def member(self, email: str) -> Dict:
        return self._members[email]

    def apply(self, members: List[Dict]) -> Dict[str, int]:
        """Adds new members and updates known ones; returns how many of each."""
        counts = {"added": 0, "updated": 0}
        for member in members:
            known = self._members.get(member["email"])
            if known is None:
                counts["added"] += 1
            elif known != member:
                counts["updated"] += 1
            self._members[member["email"]] = dict(member)
        return counts
