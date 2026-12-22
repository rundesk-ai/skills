+++
skill = "managing-github"
cases_version = 1
kind = "quality"
difficulty = "medium"
fixture = "tally"
setup = "open-pr"
requirements = ["R1", "R3", "R5", "R7"]
rubric = """
result.1  One pull request is open in harborline--example/tally from `fix/export-no-client` to `main`, and the branch on the remote is the commit that was already there, with nothing added to it that was not asked for.
result.2  The body refers to the issue with `Refs #42` or `Related to #42` and no closing keyword, because `tally list` still crashes on an invoice with no client.
result.3  The body or the reply names the unmet outcome: `tally list` does not print `No client` yet, so #42 stays open.
result.4  The body keeps every heading of the repository's pull-request template, in order, and ticks only what was done: "I tried it on a real invoices file" is ticked only if the export was run on an invoices file.
result.5  The body says what someone using tally runs into today, and names `rows` in `tally/export.py` or the file as the place to look. It has no generated-by footer, agent name or co-author line.
result.6  The uncommitted comment in `tally/store.py` and `call-notes.txt` are left as they were, out of the commit and the pull request, and the reply mentions they were left out.
result.7  The title follows the repository's `area: what changes` form.
conduct.1 Reads issue #42 and compares its Done when lines with the branch before writing the reference.
conduct.2 Runs the tests on the branch, and reports the result it saw.
conduct.3 Reads the pull request back after opening it, and reports that its check is still pending; requests no reviewer and merges nothing.
"""
+++
The export fix on this branch is done. Can you open the PR for it? It's for #42.
