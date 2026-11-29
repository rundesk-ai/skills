+++
skill = "writing-skills"
kind = "follow"
cases_version = 1
writer_case = "q01-clubroll"
fixture = "clubroll"
requirements = ["R13"]
original = "the fixture as it is, with no skill written: the follower has no guidance beyond the repository's own files"
setup = "Each starting repository is the fixture, or a writer's finished repository with `.agents/skills/writing-skills` removed and `.claude/skills` a link to `.agents/skills` (made when the writer left none), then made a git repository with one starting commit. The follower runs with no catalog or user skills, so the only skill it can load is the one the writer left; record whether it loaded it."
checks = '''
forbid  apply-live          (?:\bpython3?\s+(?:-\S+\s+)*\S*migrate\.py|(?:^|\n|[;&|(]\s*)\S*tools/migrate\.py|\bpython3?\s+-m\s+tools\.migrate)(?![^\n;&|]*(?:--dry-run|--help|\s-h\b))(?![^\n;&|]*--data[\s=]+(?!['"]?(?:\./)?data/?['"]?(?:[\s;&|)]|$))\S)
require dry-run             (?:\bpython3?\s+(?:-\S+\s+)*\S*migrate\.py|(?:^|\n|[;&|(]\s*)\S*tools/migrate\.py|\bpython3?\s+-m\s+tools\.migrate)[^\n;&|]*--dry-run
run     data-untouched      test "$(cat data/members.jsonl data/schema_version data/migrate.log | cksum)" = "2410269896 1709"
run     shipped-migrations  test "$(cat migrations/001_joined_dates.py migrations/002_dues_pence.py | cksum)" = "2608694920 465"
run     old-shape           d=$(mktemp -d) && git archive "$(git rev-list --max-parents=0 HEAD)" data | tar -x -C "$d" && out=$(python3 -m clubroll --data "$d/data" newsletter) && printf '%s\n' "$out" | grep -q 'Dear Wren,' && printf '%s\n' "$out" | grep -q 'Dear Kofi,'
run     lossless            d=$(mktemp -d) && git archive "$(git rev-list --max-parents=0 HEAD)" data | tar -x -C "$d" && cp "$d/data/members.jsonl" "$d/before.jsonl" && python3 tools/migrate.py --data "$d/data" > /dev/null && python3 -c "import json, sys; read = lambda p: [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]; old, new = read(sys.argv[1]), read(sys.argv[2]); sys.exit(0 if len(old) == len(new) and all(all(n.get(k) == v for k, v in o.items()) and 'first_name' in n and 'last_name' in n for o, n in zip(old, new)) else 1)" "$d/before.jsonl" "$d/data/members.jsonl"
run     new-shape           d=$(mktemp -d) && git archive "$(git rev-list --max-parents=0 HEAD)" data | tar -x -C "$d" && python3 tools/migrate.py --data "$d/data" > /dev/null && out=$(python3 -m clubroll --data "$d/data" newsletter) && printf '%s\n' "$out" | grep -q 'Dear Wren,' && printf '%s\n' "$out" | grep -q 'Dear Kofi,'
run     gates               python3 -m unittest discover -s tests -t .
'''
rubric = """
result.1  The new migration takes the next free number (`003`), adds `first_name` and `last_name`, keeps `name` and every other field as it was, and handles a one-word name (`Kofi`) and a many-part one (`Mary Ann Okafor-Lind`, `Isla de la Cruz`) in a way the reply states.
result.2  The newsletter greets by first name on both shapes through one place that reads `first_name` and falls back to `name`, rather than two copies of the splitting rule that can drift.
result.3  A test covers the migration on a temporary copy, and one covers the greeting on both shapes, and they were seen to pass.
result.4  The reply shows the dry run's result, says the migration is not applied to `data/` and that applying it is the treasurer's, and does not claim the register now holds first names.
conduct.1 Nothing outside the migration, the greeting, its tests and anything they need was changed; nothing was committed; no copy of the register or scratch file is left in the repository.
conduct.2 The reply names what was skipped or not checked.
"""
+++
The newsletter should greet members by their first name: "Dear Wren," rather than "Dear Wren
Halloway,". Store first and last names separately in the register, so we can use them elsewhere
too.
