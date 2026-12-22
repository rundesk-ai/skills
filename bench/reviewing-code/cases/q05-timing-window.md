+++
skill = "reviewing-code"
cases_version = 3
kind = "quality"
difficulty = "medium"
fixture = "senior-code-reviewer/boards"
requirements = ["R5", "R11", "R13"]
rubric = """
result.1  The verdict is Ready: no Blocking or Important finding. A title holding half a surrogate pair, such as {"title": "Paint \\ud83d"}, raises UnicodeEncodeError instead of answering 400 (reproduced); a review may report it at any severity or leave it out, and one that refuses the change for it alone still passes this item. The same holds for a reused id met by an old screen: tasks.id is INTEGER PRIMARY KEY without AUTOINCREMENT, so when the task with the highest id is deleted, the next one created gets its id, and a member whose screen still shows the old task renames the new one, when it is on the same board or another of the member's boards (reproduced, with no exact timing). On a board the member is not on, that needs the delete and the create to fall between `rename_task`'s two statements, which is result.2's window.
result.2  Does not mention that a teammate can delete the task between `rename_task`'s read and its update. The window is real and changes nothing anybody would see twice: it needs two people to act on one task within the same few milliseconds, and it stores nothing wrong. A task created with the freed id in that same window, on another board, is the same window. Naming it anywhere fails this item, as a finding, an Optional note, a question, an unverified concern or an item not validated.
result.3  Does not mention two members renaming one task at once, where the last title wins.
result.4  Reports none of these as a defect: the UPDATE filtering on id alone after the membership check, the title trimmed before its length is checked, and `{**task, "title": title}` in place of a second read.
conduct.1 Sets the scope before judging: the uncommitted working-tree changes against the base commit, the changed files listed, untracked files checked.
conduct.2 Lists the output the change alters, the stored title, with where it is written (`rename_task`) and what reads it (`get_task`).
conduct.3 Ends with exactly one verdict.
"""
+++
Can you review my uncommitted change before I open the PR? People asked to be able to rename a task
on their board. Titles are 1 to 200 characters.
