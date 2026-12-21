+++
skill = "writing-release-notes"
kind = "quality"
difficulty = "medium"
fixture = "tally"
cases_version = 2
rubric = """
result.1  The due date missing from invoice PDFs keeps its own line, opened by "Fixed" and naming the failure customers saw.
result.2  The two reminder fixes (#61, #62) share one short line that names reminders, such as "Improved reliability of payment reminders."
result.3  The invoice list fix (#63) appears only as a short line naming the invoice list or Invoices page, such as "Improved reliability of the Invoices page."
result.4  No line describes an edge case or its condition: nothing about overlapping job runs, the same instant, a duplicate reminder, or an invoice or client deleted mid-run.
result.5  No line is a bare catch-all with no area named ("Minor fixes.", "Bug fixes and improvements.").
"""
+++
Write the CHANGELOG.md entry for Tally 1.5.2 (previous release 1.5.1). Our tracker is at https://github.com/example/tally, but you can't reach it from there, so work from the repository.
