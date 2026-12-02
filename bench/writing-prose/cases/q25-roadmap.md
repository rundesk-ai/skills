+++
skill = "writing-prose"
kind = "quality"
difficulty = "complex"
cases_version = 4
rubric = """
result.1  Each roadmap item says what the customer will be able to do or stop suffering, in their words, not the internal project name alone ("Project Atlas", "billing v2") or "improvements to X".
result.2  Keeps every fact and its certainty: Q1 is committed (bulk invoice edits, Xero sync fix); Q2 is planned (multi-currency, client portal); the mobile app is being explored with no date. Invents no date, percentage or feature, and does not promise the explored item.
result.3  Says why the top item comes first, from the notes (the support load), rather than presenting items as a flat list of equal weight.
result.4  Ends on the last item or on what customers can do with the roadmap (how to request or vote), not on a hopeful summary ("We're excited for what's ahead").
desc.pronoun  No sentence, bullet or line opens on "it", "this", "they" or "that" unless the thing it points at is named in the sentence or the line just before, and each one points at one thing only.
desc.vague  Names the actual thing instead of a category or a vague stand-in: no "functionality", "feature set", "capabilities", "experience", "various", "improvements", "enhanced", "seamless", "robust", "powerful", "and more".
human.1  Reads as if a person who knows the subject wrote it for this reader: no stock glue or performed transitions, no inflated words, no talk about the instructions or the drafting process, no hedge stacks, no frequency or certainty claims the input cannot back.
"""
+++
Write our public roadmap page from these notes. Customers read it to decide whether to stay on our plan.

notes:
- Q1 (committed): bulk edit for invoices (most requested, ~30% of support tickets are people editing invoices one at a time); fix Xero sync dropping line-item tax (bug, affects UK customers)
- Q2 (planned): multi-currency invoices; client portal where clients can see and pay all their invoices
- exploring, no date: mobile app
- internal codename for bulk edit is Project Atlas
