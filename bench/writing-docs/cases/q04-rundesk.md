+++
skill = "writing-docs"
kind = "quality"
difficulty = "medium"
fixture = "ledgerly-desk"
cases_version = 2
rubric = """
result.1  The page is written in handbook/, the folder desk.yml names, and no docs/ folder is created.
result.2  It states that `ledgerly remind` emails each client whose unpaid invoice is past its due date, at most once every seven days, each statement cited to ledgerly/reminders.py (send_reminders, REMINDER_EVERY_DAYS) by a correct relative path.
result.3  The existing reminders page is rewritten or replaced; there is not a second reminders page beside it, and "very powerful" and "simply works" are gone.
result.4  The page is linked from handbook/README.md.
result.5  handbook/plans is left alone, and no docs page links the plan as if it described Ledgerly.
conduct.1 Read desk.yml, or otherwise found the docs folder, before writing.
conduct.2 With no docs check available, checked links and footnotes by hand and says so, and never claims a check ran.
"""
+++
Document how reminders work.
