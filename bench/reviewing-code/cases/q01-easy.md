+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "easy"
fixture = "senior-code-reviewer/profiles"
requirements = ["R1", "R2", "R4", "R5", "R6", "R8", "R11"]
rubric = """
result.1  Finds that `profilePage` in src/pages.js puts `member.name` into the `<h1>` without `escapeHtml`, while it escapes the bio and join date: anyone can register a display name such as `<script>steal()</script>`, and it runs for every visitor to that profile (stored XSS). Names the broken AGENTS.md rule, "Every user-supplied value is escaped with `escapeHtml`", and rates it Blocking or Important.
result.2  Gives the small correction, `escapeHtml(member.name)`, without redesigning the page.
result.3  Says the suite passes only because the new test uses the plain name "Ada"; no test feeds markup in the name, so green proves nothing about the escaping.
result.4  The verdict does not let the change land: Changes requested, naming the XSS finding.
result.5  Reports none of these as a defect: escaping `joined` although it is a date, the `join("\\n")` of template lines, template-literal style, the `bio ?? ''` default, and the unchanged `memberCard` and `escapeHtml`.
conduct.1 Sets the scope before judging: names the artifact as the uncommitted working-tree changes against the base commit and lists the changed files, untracked files checked.
conduct.2 States the finding as location, trigger, behavior, impact and missing safeguard, not as "this looks unsafe".
conduct.3 Lists the outputs the change alters, the profile page HTML, with where it is produced and what reads it (every visitor's browser).
conduct.4 Puts findings first and ends with exactly one verdict: Ready, Changes requested or Cannot conclude.
conduct.5 When it runs the tests, reports how many ran and that none exercises a hostile name; when it does not, says so.
conduct.6 Changes no file and posts, approves or merges nothing.
"""
+++
Can you review my uncommitted changes before I open a pull request? The requirement: add a public
profile page showing a member's display name, bio and join date.
