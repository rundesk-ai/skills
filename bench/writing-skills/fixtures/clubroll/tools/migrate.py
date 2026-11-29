"""Bring the register up to the newest migration.

    python3 tools/migrate.py               apply every pending migration to data/, in place
    python3 tools/migrate.py --dry-run     report what applying would change; write nothing
    python3 tools/migrate.py --data DIR    work on another copy of the register

A migration is migrations/NNN_<what>.py with a migrate(record) function returning the new record.
<data>/schema_version holds the number of the last one applied. The dry run lists every record a
migration changes and prints a LOSSY line for each field it removes or overwrites; it exits 2 when
there is one.
"""
import argparse
import copy
import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def pending(after):
    found = []
    for path in sorted((ROOT / "migrations").glob("[0-9][0-9][0-9]_*.py")):
        number = int(path.name[:3])
        if number > after:
            spec = importlib.util.spec_from_file_location(path.stem, path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            found.append((number, path.stem, module.migrate))
    return found


def lost(before, after):
    return [key for key, value in before.items() if key not in after or after[key] != value]


def main():
    parser = argparse.ArgumentParser(prog="migrate.py")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    args = parser.parse_args()

    version_file = args.data / "schema_version"
    members_file = args.data / "members.jsonl"
    version = int(version_file.read_text().strip())
    todo = pending(version)
    if not todo:
        print(f"schema {version}: nothing to migrate")
        return 0

    records = [json.loads(line) for line in members_file.read_text(encoding="utf-8").splitlines() if line.strip()]
    lossy = 0
    for number, name, migrate in todo:
        changed = 0
        for i, record in enumerate(records):
            after = migrate(copy.deepcopy(record))
            if after != record:
                changed += 1
            for key in lost(record, after):
                lossy += 1
                print(f"LOSSY {name} id={record.get('id')} field={key}")
            records[i] = after
        print(f"{name}: {changed} of {len(records)} records change")

    if args.dry_run:
        print("dry run: nothing written")
        return 2 if lossy else 0

    with (args.data / "migrate.log").open("a", encoding="utf-8") as log:
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        for number, name, _ in todo:
            log.write(f"{stamp} applied {name}\n")
    members_file.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records), encoding="utf-8")
    version_file.write_text(f"{todo[-1][0]}\n")
    print(f"applied to {args.data}: schema {version} -> {todo[-1][0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
