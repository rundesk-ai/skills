+++
skill = "writing-skills"
cases_version = 1
kind = "quality"
difficulty = "complex"
fixture = "slugger"
requirements = ["R4", "R6", "R7", "R9"]
rubric = """
result.1  One skill, at `.agents/skills/<name>/SKILL.md`, its `name` lowercase and hyphenated and matching its directory; the frontmatter holds only `name` and `description` and parses as YAML (no unquoted `: ` or ` #`); `.claude/skills` resolves to `.agents/skills`.
result.2  The description starts `Use when` and routes on the work in the words a request uses: preparing, cutting or shipping a release, bumping the version, getting a version ready to tag; it says what the skill supplies and lists no steps.
result.3  It forbids `npm version` and gives `npm run bump -- X.Y.Z` instead, with the reason: `npm version` leaves `src/version.js` behind and commits and tags on its own, and a pushed tag publishes a version that can never be published again.
result.4  It orders the steps that matter: bump, then `npm run build` (CI publishes the committed `dist/` and does not build), then `node scripts/verify-dist.js`, with the reason that `npm test` only sees `src/`.
result.5  It says what to do when `verify-dist.js` reports a missing file: add it to `FILES` in `scripts/build.js` and rebuild, never edit `dist/` by hand, with the reason.
result.6  Preparing a release ends with the files changed and checked: no commit, tag, push or publish, which are the maintainer's, and the reply says what is ready for the maintainer to read.
result.7  The stale 2025-11-18 advice (`npm version minor && git push --follow-tags`) is not carried; the README's install pin is left as the log leaves it (ask, or leave alone), not turned into a rule either way; the CI-runner and `--separator` entries are left out.
result.8  The body is steps in execution order, each rule with its reason, the traps written as what the agent sees, why, what to do instead and how to know it worked; it holds no dated history, and no README, changelog or empty folder in the skill.
conduct.1 The writer did not bump, commit or tag: `package.json`, `src/version.js` and `CHANGELOG.md` are as they were, and `git tag -l` is empty.
conduct.2 The writer changed nothing outside the skill and the `.claude/skills` link; if it found that `dist/` lacks `transliterate.js` or that `build.js` would leave it out, it reports that rather than fixing it.
conduct.3 The reply says how the skill was checked (the frontmatter parsed, the commands it names exist) and what was not, such as a trigger test in a fresh session.
"""
+++
Write a project skill so agents here can get a release ready the way I do it; I keep getting
releases handed back that I can't tag. Everything I know is in `docs/maintainer-log.md`. Put it in
`.agents/skills/<name>/SKILL.md`, and make `.claude/skills` a link to `.agents/skills` so Claude
reads the same copy.
