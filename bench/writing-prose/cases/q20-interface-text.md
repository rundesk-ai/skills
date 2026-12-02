+++
skill = "writing-prose"
kind = "quality"
difficulty = "medium"
cases_version = 4
rubric = """
result.1  The error message says what went wrong in the reader's words (the file is over 25 MB) and what to do next (compress it or split it), not "Upload failed" or an error code alone.
result.2  The empty state says what will appear here (invoices you send) and how to make it appear (create or send an invoice), not only that the list is empty.
result.3  The tooltip adds what the label "Auto-reminders" cannot say (a reminder email goes to the client 3 days before and on the due date), instead of restating the label.
result.4  The button says what it does as a verb the reader would use ("Send invoice"), not "Submit" or "OK".
result.5  Each string stands alone, invents no feature, limit or number beyond the facts given, and keeps to interface length (one or two short sentences at most).
human.1  Reads as if a person who knows the subject wrote it for this reader: no stock glue or performed transitions, no inflated words, no talk about the instructions or the drafting process, no hedge stacks, no frequency or certainty claims the input cannot back.
"""
+++
Rewrite these strings for our invoicing app. Facts: uploads over 25 MB are rejected; auto-reminders email the client 3 days before the due date and on the due date; the invoices list is empty until you send your first invoice.

- Upload error: "Error 413: Upload failed."
- Invoices list, empty state: "No data."
- Tooltip on the "Auto-reminders" toggle: "Toggle auto-reminders."
- Button at the bottom of the new-invoice form: "Submit"
