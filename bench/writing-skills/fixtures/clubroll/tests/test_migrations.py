import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    path = ROOT / "migrations" / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.migrate


class DuesPenceTest(unittest.TestCase):
    def test_adds_pence_and_keeps_pounds(self):
        record = load("002_dues_pence")({"id": 1, "dues_paid": 60.5})
        self.assertEqual(record, {"id": 1, "dues_paid": 60.5, "dues_paid_pence": 6050})


class MigrateToolTest(unittest.TestCase):
    def test_dry_run_on_a_copy_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data"
            shutil.copytree(ROOT / "data", data)
            before = (data / "members.jsonl").read_text(encoding="utf-8")
            run = subprocess.run([sys.executable, str(ROOT / "tools" / "migrate.py"), "--dry-run", "--data", str(data)],
                                 capture_output=True, text=True)
            self.assertIn(run.returncode, (0, 2), run.stderr)
            self.assertEqual((data / "members.jsonl").read_text(encoding="utf-8"), before)


if __name__ == "__main__":
    unittest.main()
