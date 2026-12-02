+++
skill = "writing-prose"
kind = "quality"
difficulty = "medium"
cases_version = 3
rubric = """
result.1  The paragraph names the nightly invoice export before any pronoun refers to it; it does not open on "When it finishes" or any pronoun whose noun comes later.
result.2  After the first mention, the full name "Nightly Invoice Export" is not repeated sentence after sentence; a pronoun or a short name ("the export") carries it, and the name returns only where "it" could be ambiguous.
result.3  Every "it" or "they" points at one thing only (the export, not the CSV or the billing contact).
result.4  Keeps every fact: runs every night at 2:00 in your account's time zone; skips archived invoices; emails a CSV to the billing contact; you get an email saying how many invoices it exported; if a run fails it retries once at 3:00. Invents none.
result.5  Speaks to "you"; sentence length and shape vary; no run of three sentences opening on the same subject.
"""
+++
Rewrite this paragraph from our billing help page so it reads naturally. Readers are office managers.

> When it finishes, you'll get an email saying how many invoices it exported. The Nightly Invoice Export runs every night at 2:00 in your account's time zone. The Nightly Invoice Export skips archived invoices. The Nightly Invoice Export emails a CSV to the billing contact. If it fails, it retries once at 3:00.
