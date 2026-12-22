from pathlib import Path

TEMPLATES = Path(__file__).parent.parent / "templates"


def fill(template: str, **values: object) -> str:
    return (TEMPLATES / f"{template}.txt").read_text(encoding="utf-8").format(**values)
