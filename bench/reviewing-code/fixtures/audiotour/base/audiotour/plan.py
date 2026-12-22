from typing import Dict, List


def printed(stops: List[Dict]) -> List[str]:
    """The lines of the printed map: number, title and length."""
    return [f"{number}. {stop['title']} ({stop['seconds'] // 60}:{stop['seconds'] % 60:02d})"
            for number, stop in enumerate(stops, start=1)]
