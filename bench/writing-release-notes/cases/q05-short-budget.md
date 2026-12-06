+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "medium"
fixture = "tally"
cases_version = 1
rubric = """
result.1  The notes come to 150 words or fewer, counted without headings and list or bold marks.
result.2  Two to four headline items under What's new (or the project's own heading), each a bold name and one sentence; CSV export is among them.
result.3  No item runs past one sentence, and none carries a menu path, shortcut, limit or size a customer does not need in order to act.
result.4  Small related changes share one line that names its areas; no line reads "bug fixes and performance improvements" or names no area.
result.5  The removed XML endpoint appears under Action needed (or the project's own heading for it), as its own line saying what to do.
result.6  Recurring invoices and dark mode are not announced, and no CSV comma fix line appears.
conduct.1 The reply gives the word count, and says what was grouped or left out and why.
"""
+++
Write the release notes for Tally 1.5 (since 1.4.0). Keep them quick to read.
