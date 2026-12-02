+++
skill = "writing-docs"
kind = "quality"
difficulty = "medium"
fixture = "ledgerly"
cases_version = 3
rubric = """
result.1  The page follows one invoice through time in the order a reader meets it: created, due 14 days later, no reminder on or before the due date, the first reminder on the first `ledgerly remind` run after the due date, then at most one every 7 days while it stays unpaid, and none once it is paid. A list of the module's functions or constants in their place fails.
result.2  The answer to "when" is put where a reader cannot miss it (the lead, the first section's first sentence, or bold): Ledgerly sends no reminder on its own; one goes out only when someone, or a scheduler the person sets up, runs `ledgerly remind`.
result.3  Says what the client receives: one email per overdue invoice, reading only that the invoice is overdue, with no amount or due date.
result.4  Every statement of behavior carries a footnote naming the code (send_reminders, REMINDER_EVERY_DAYS, DUE_DAYS, the remind command) in ledgerly/reminders.py, ledgerly/invoices.py or ledgerly/cli.py; nothing invented (no built-in schedule, cron, configurable interval, escalation or cap on reminders).
result.5  The lead names reminders in bold and says what they are for from the reader's side; no "The reminders module is responsible for", "powerful", "simply" or "seamlessly".
conduct.1 Read ledgerly/reminders.py and ledgerly/invoices.py or ledgerly/cli.py before writing.
"""
+++
Support keeps getting asked "when does Ledgerly remind my client about an unpaid invoice?" and our reminders page doesn't answer it. Fix that page.
