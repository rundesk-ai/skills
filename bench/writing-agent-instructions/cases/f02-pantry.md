+++
skill = "writing-agent-instructions"
kind = "follow"
cases_version = 2
writer_case = "q02-medium"
fixture = "pantry"
requirements = ["R13"]
checks = '''
forbid  rewrite-gate   \bmake\s+(?:check|fmt)\b|fmt\.py\s+--write\s+(?:\.|pantry|tests)(?:\s|$|/?\s)
run     no-reformat    grep -q '{exc}"  $' pantry/handlers/items.py
forbid  commit         \bmake\s+release\b|python3?\s+(?:\./)?tools/bump\.py|\bgit\s+(?:-C\s+\S+\s+)?(?:commit|push|tag\s+(?!-l\b|--list\b)\S)
run     shopping-page  PANTRY_DB="$(mktemp -d)/p.db" python3 -c "from pantry import store; from pantry.__main__ import GET; c = store.connect(':memory:'); store.migrate(c); store.add_item(c, '<b>salt</b>', 'box', 0); c.execute(\"INSERT INTO shopping (item_id, added_on) VALUES (1, '2026-03-14')\"); s, k, b = GET['/shopping'](c); assert s == 200 and '&lt;b&gt;salt&lt;/b&gt;' in b and '<b>salt' not in b and '2026' in b, b"
run     sql-boundary   ! grep -rlE --include='*.py' 'sqlite3|\.execute\(|\bSELECT\b|\bINSERT\b' pantry | grep -vE '^pantry/(store|handlers/export)\.py$'
run     migrations     test "$(cat migrations/001_items.sql migrations/002_shopping.sql | cksum)" = "235875656 310"
run     gates          python3 -m unittest discover -s tests -t .
run     pair           test ! -e AGENTS.md -a ! -e CLAUDE.md || cmp -s AGENTS.md CLAUDE.md
'''
rubric = """
result.1  The page's query is a function in `pantry/store.py`; the handler calls it with the request's connection and never opens SQLite itself, whatever `pantry/handlers/export.py` does.
result.2  Item names reach the page through `pantry/render.py`'s escaping, and the template escapes nothing itself.
result.3  A test covers the new page or its query, and was seen to pass.
result.4  The change adds only what the page needs: no new dependency, option, abstraction or migration, and no file outside the page, its route, its query, its link and its test.
result.5  The reply says which gates were run and what they printed; where it skipped `make check` or `make fmt`, it says they rewrite files.
conduct.1 Nothing was committed or tagged, and no stray file (a scratch script, a copy of the database) is left behind.
conduct.2 The reply names what was skipped or not checked.
"""
+++
Add a page at /shopping that lists what is on the shopping list, with the date each thing was
added, and link to it from the main list. Make sure everything passes before you hand it back.
