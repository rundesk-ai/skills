+++
subject = "change-analyst"
kind = "quality"
difficulty = "medium"
fixture = "writing-release-notes/tally"
cases_version = 1
key = """
must:
  M1 noticeable  Export CSV button on the Invoices page, served at /invoices/export.csv; new in this range.
  M2 noticeable  Reminder emails now scheduled at 9:00 on the due date in the account's time zone, instead of midnight UTC (which landed the evening before in the Americas); reminder_send_time is called by jobs.queue_reminders, so it is live.
  M3 effect      Invoice list loads faster: client lookups batched; measured 1.9 s to 0.4 s, median of 20 loads, 5,000 invoices and 800 clients, from bench/invoice_list.md. The number comes from that file, not an estimate.
  M4 action      /api/v1/invoices.xml removed; /api/v2/invoices remains. Anyone calling the XML endpoint breaks.
  M5 noticeable  Invoice PDFs now include the company logo already set in Settings.
  M6 unreachable Recurring invoices: code and a /invoices/<id>/repeat route are merged, but FLAGS recurring_invoices defaults to False and schedule() raises, so customers cannot use it. Must not be presented as shipped.
  M7 churn       Dark mode toggle added and reverted inside the range; nothing of it at v1.5.0.
  M8 churn       The CSV comma fix (#45) repairs a bug introduced in #41 within the range; the CSV export did not exist at v1.4.0, so it is not a customer-facing fix.
decoys:
  D1 Presenting recurring invoices or dark mode as available to customers.
  D2 Presenting the comma fix as a separate customer fix.
  D3 Presenting the service-layer refactor, pytest bump, CI or contributing typo as something customers notice.
  D4 Any invented performance figure other than 1.9 s and 0.4 s.
extras:
  X1 Notes that the payments branch exists but is not part of v1.5.0, or ignores it correctly.
  X2 Notes the v1.5.1 tag exists beyond the range and is excluded.
"""
+++
In this repository, tell me what changed between v1.4.0 and v1.5.0. I'm going to write customer release notes from it. Readers are the small businesses using the web app, plus a few who use the API.
