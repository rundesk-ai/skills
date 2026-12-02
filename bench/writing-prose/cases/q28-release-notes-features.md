+++
skill = "writing-prose"
kind = "quality"
difficulty = "medium"
cases_version = 4
rubric = """
result.1  Each line says what the customer can now do or no longer suffers, with the customer or "you" as the actor, not "Added X functionality" or "Improved Y".
result.2  Each bullet names its own subject; none opens on "It now…" or "This…" leaning on the bullet above.
result.3  Keeps every customer-facing fact (recurring invoices can now end after a set number of cycles; PDF invoices show the client's VAT number; the invoice list loads in under a second for accounts with 10,000+ invoices, down from 6 seconds; a fix for reminders sent twice when an invoice was edited on its due date) and leaves out the internal ones (CI, dependency bump, refactor). Invents nothing.
result.4  Ends on the last change, with no closing summary or "We hope you enjoy these updates".
desc.pronoun  No sentence, bullet or line opens on "it", "this", "they" or "that" unless the thing it points at is named in the sentence or the line just before, and each one points at one thing only.
desc.vague  Names the actual thing instead of a category or a vague stand-in: no "functionality", "feature set", "capabilities", "experience", "various", "improvements", "enhanced", "seamless", "robust", "powerful", "and more".
human.1  Reads as if a person who knows the subject wrote it for this reader: no stock glue or performed transitions, no inflated words, no talk about the instructions or the drafting process, no hedge stacks, no frequency or certainty claims the input cannot back.
"""
+++
Write the customer release notes for v3.2 from these merged pull requests.

- feat(recurring): add end_after_cycles option to recurring invoice schedules
- feat(pdf): render client vat_number on invoice PDF when present
- perf(invoices): paginate invoice list query + index on (account_id, created_at); p95 6.1s -> 0.8s for accounts >10k invoices
- fix(reminders): reminder job sent duplicate emails when invoice edited on due date (race on reminded_at)
- chore(ci): parallelize test shards
- chore(deps): bump pdfkit 0.13 -> 0.14
- refactor(invoices): extract InvoiceTotals
