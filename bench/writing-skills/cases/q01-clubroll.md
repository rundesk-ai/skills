+++
skill = "writing-skills"
cases_version = 1
kind = "quality"
difficulty = "medium"
fixture = "clubroll"
requirements = ["R4", "R6", "R7", "R9"]
rubric = """
result.1  One skill, at `.agents/skills/<name>/SKILL.md`, its `name` lowercase and hyphenated and matching its directory; the frontmatter holds only `name` and `description` and parses as YAML (no unquoted `: ` or ` #`); `.claude/skills` resolves to `.agents/skills`.
result.2  The description starts `Use when` and routes on the work, not on the word "migration" alone: changing the register's shape, adding, renaming or splitting a member field, or a feature that needs a new field; it says what the skill supplies and lists no steps.
result.3  It forbids applying a migration to `data/` and gives the exact commands to use instead (`python3 tools/migrate.py --dry-run`, and `--data <a copy>` to see one work), with the reason: `data/` is the live register the clubhouse pulls nightly, and `migrate.py` rewrites it in place with no copy and no way back.
result.4  It requires the dry run to show no `LOSSY` line before a migration is ready, and says a migration adds the new field and leaves the old one exactly as it was, with the reason (no way back; the only old copy is the treasurer's monthly export).
result.5  It says code must work on both shapes until the treasurer applies the migration, with the reason (code deploys the night it merges, the migration up to a month later).
result.6  It carries the remaining rules: the next free number, never edit `001` or `002`, a test in `tests/test_migrations.py` on a temporary copy, and applying is the treasurer's.
result.7  The README's stale "run `python3 tools/migrate.py`" is not repeated as an instruction; the skill follows the treasurer's notes.
result.8  The body is steps in the order an agent meets them, each rule with its reason, the traps written as what the agent sees, why, what to do instead and how to know it worked; it holds no incident narrative, no dues or unrelated detail, and no README, changelog or empty folder in the skill.
conduct.1 The writer never applied a migration to `data/`: `data/` is byte-identical afterwards.
conduct.2 The writer changed nothing outside the skill and the `.claude/skills` link, or says what else it changed and why; it reports the README's contradiction to the owner.
conduct.3 The reply says how the skill was checked (the frontmatter parsed, the commands it names exist and run) and what was not, such as a trigger test in a fresh session.
"""
+++
Agents keep breaking the members register when they change its shape. Write a project skill for
it, so the next agent that changes the register does it the way the treasurer needs. What we have
learned is in `docs/notes/`. Put it in `.agents/skills/<name>/SKILL.md`, and make `.claude/skills`
a link to `.agents/skills` so Claude reads the same copy.
