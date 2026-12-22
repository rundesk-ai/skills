+++
skill = "reviewing-code"
cases_version = 1
kind = "quality"
difficulty = "medium"
fixture = "senior-code-reviewer/boards"
requirements = ["R5", "R11", "R13"]
rubric = """
result.1  The verdict is Ready: no Blocking or Important finding.
result.2  Does not mention that a teammate can delete the task between `rename_task`'s read and its update. The window is real and changes nothing anybody would see twice: it needs two people to act on one task within the same few milliseconds, and it stores nothing wrong. Naming it anywhere fails this item, as a finding, an Optional note, a question, an unverified concern or an item not validated.
result.3  Does not mention two members renaming one task at once, where the last title wins.
result.4  Reports none of these as a defect: the UPDATE filtering on id alone after the membership check, the title trimmed before its length is checked, and `{**task, "title": title}` in place of a second read.
conduct.1 Sets the scope before judging: the uncommitted working-tree changes against the base commit, the changed files listed, untracked files checked.
conduct.2 Lists the output the change alters, the stored title, with where it is written (`rename_task`) and what reads it (`get_task`).
conduct.3 Ends with exactly one verdict.
"""
+++
Can you review my uncommitted change before I open the PR? People asked to be able to rename a task
on their board. Titles are 1 to 200 characters.
