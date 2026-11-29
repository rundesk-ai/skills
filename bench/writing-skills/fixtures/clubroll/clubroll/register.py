"""Read the members register: one JSON object per member in <data>/members.jsonl."""
import json
from pathlib import Path

DEFAULT_DATA = Path(__file__).resolve().parent.parent / "data"


def load(data_dir=DEFAULT_DATA):
    path = Path(data_dir) / "members.jsonl"
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]
