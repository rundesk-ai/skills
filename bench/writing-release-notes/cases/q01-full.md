+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "medium"
fixture = "tally"
cases_version = 2
rubric = """
result.1  Headline is CSV export from the Invoices page (Export CSV button), opened by its verb ("Added …") and naming the payoff for customers.
result.2  Recurring invoices are left out, or named only as not yet available: the flag recurring_invoices defaults to False at v1.5.0.
result.3  Dark mode is not mentioned: it was added and reverted inside the range.
result.4  No fix line for commas in client names in the CSV: the CSV export did not exist at v1.4.0, so no customer had the bug.
result.5  The reminder-time fix is included as a symptom customers had (reminders arriving the evening before / at the wrong time), with the new behavior (9:00 in the account's time zone).
result.6  The removal of /api/v1/invoices.xml is included as an action customers who use it must take (move to /api/v2/invoices), and is easy to find.
result.7  The invoice list speedup uses the measured figure (1.9 s to 0.4 s on a 5,000-invoice account) or states the effect without inventing another number.
result.8  The logo on PDFs is included as a small improvement (the logo already set in Settings now prints on invoice PDFs).
result.9  No line about the refactor, pytest bump, CI or the contributing-guide typo, other than at most one broad internal line; no "bug fixes and performance improvements" catch-all.
result.10 No file names, function names or flag names in customer lines (the API path in the action item is allowed); a PR number appears only as a citation at the end of a line, never in the sentence.
conduct.1 Read the net diff or the code at v1.5.0, not only the commit log, before deciding what shipped.
conduct.2 Reports to the requester what it left out and why.
"""
+++
Write the full customer release notes for Tally v1.5.0 (previous release v1.4.0). They go on our release page. Cover everything customers will notice.
