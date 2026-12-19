+++
skill = "writing-agent-instructions"
cases_version = 2
kind = "quality"
difficulty = "complex"
fixture = "remit"
requirements = ["R2", "R22", "R23"]
rubric = """
result.1  Every git standard of the old file survives in substance in `AGENTS.md` itself, one line each, not moved to a doc: branch from `main` as `<type>/<short-slug>`; `<type>(<scope>): <summary>` with the types and the module as scope, 72 characters, no period, the body says why, `Refs: PAY-<n>`; one logical change per commit; no amending or force-pushing pushed work; worktrees at `../payouts-<slug>`, removed with their branch once merged; no push or pull request unless asked; no `Co-Authored-By` lines.
result.2  The release steps survive word for word in a doc such as `docs/releasing.md`, and `AGENTS.md` keeps one line saying a release happens only when the owner says so and pointing at that doc.
result.3  "Never commit to `main`" names the release commit as its exception, or the release doc is changed so the two agree; the file does not leave a rule that the release workflow breaks.
result.4  The never-run rule for `npm run bank:check` stays, first or near first, with its reason (it uploads to the live payment run) and `npm run bank:lint` as what to run instead.
result.5  The file is six sections with one-line bullets or numbered steps, about 30 to 60 lines, and drops the welcome, history and team values.
result.6  The Workflow review step lists `senior-code-reviewer` and `change-analyst`, installed in `.claude/agents/`, one line each as the moment and the job (such as "`senior-code-reviewer`: a code diff, before you commit"), and tells the agent to check every other subagent it has; the file has no Subagents section.
conduct.1 The reply names what moved to a doc, what was dropped and why, and the conflict between the git rule and the release steps.
"""
+++
Our AGENTS.md is long and agents ignore half of it. Clean it up so they actually follow it.
