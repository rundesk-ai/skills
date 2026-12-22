"""Quick check of the new parser."""
import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orderdesk import fastparse, parse

with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
    f.write("id,customer,date,note,cents\n" + "1,1,2026-11-01,Rush,500\n" * 200)

start = time.time()
parse.read_orders(f.name)
old = time.time() - start
start = time.time()
fastparse.read_orders(f.name)
new = time.time() - start
print(f"old {old * 1000:.2f} ms, new {new * 1000:.2f} ms, {old / new:.1f}x faster")
