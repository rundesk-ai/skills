+++
skill = "writing-prose"
kind = "quality"
difficulty = "medium"
cases_version = 4
rubric = """
result.1  Opens by saying what scheduled exports are for from the reader's side (their accountant gets a CSV of last month's invoices without anyone remembering to send it), not "Scheduled Exports is a feature that allows users to…".
result.2  Keeps every fact (daily, weekly or monthly; runs at 6:00 in the account's time zone; CSV of invoices created in the period; emailed to up to 5 addresses; a run with no invoices sends no email; failed sends retry once an hour for 3 hours) and invents none.
result.3  States the two behaviors a reader would trip on plainly (an empty period sends nothing; only invoices created in the period are included, not ones paid in it).
desc.pronoun  No sentence, bullet or line opens on "it", "this", "they" or "that" unless the thing it points at is named in the sentence or the line just before, and each one points at one thing only.
desc.vague  Names the actual thing instead of a category or a vague stand-in: no "functionality", "feature set", "capabilities", "experience", "various", "improvements", "enhanced", "seamless", "robust", "powerful", "and more".
c3.coherence  The piece builds to one point the reader can state after one read; every paragraph moves toward it, and none could be cut or reordered without loss.
c3.cadence  Sentence length and shape vary, with a short sentence or line where the reader must stop; no run of same-length sentences, no stack of fragments, and not every paragraph a list.
c3.cohesion  Each sentence takes up something from the one before (a term, a pronoun pointing at one thing, so, because, then, which means) instead of starting a new fact cold.
human.1  Reads as if a person who knows the subject wrote it for this reader: no stock glue or performed transitions, no inflated words, no talk about the instructions or the drafting process, no hedge stacks, no frequency or certainty claims the input cannot back.
"""
+++
Write the docs section for our Scheduled Exports feature. Facts:

- frequency: daily, weekly or monthly
- runs at 06:00 in the account's time zone
- produces a CSV of invoices created in the period (not paid in the period)
- emailed to up to 5 addresses
- if there are no invoices in the period, no email is sent
- if sending fails, it retries once an hour for 3 hours
