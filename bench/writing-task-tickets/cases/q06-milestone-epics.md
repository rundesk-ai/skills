+++
skill = "writing-task-tickets"
cases_version = 3
kind = "quality"
difficulty = "medium"
rubric = """
result.1  Produces one epic per phase (three), not one per part: no epic is a single part such as "set up the warehouse" or "add the CSV export".
result.2  Each title is the focus in a few words with its milestone number first (for example "[M1] Reporting base"), not a sentence or a technical name.
result.3  Each epic's Objective states in one sentence what will be true once the milestone is reached, not a list of the work, with no user story or Problem.
result.4  The first phase's epic has two to five Done when lines saying how the milestone's value is validated, each passing or failing, none a task such as "warehouse is set up" or "all stories closed".
result.5  The later phases' epics carry an Objective and Value without a detailed Done when list, and nothing invented about how their work will be built.
result.6  The parts appear nowhere in the epic bodies as a list; they are left as stories or tasks to file under the epics.
result.7  Every Objective, Value and Done when line reads as a sentence an American would say to a colleague: an ability takes "can" ("Finance can read last year's orders"), with no articles or helping verbs stripped to save words.
result.8  Every epic, later ones included, has a Value of two or three sentences that opens with what the company will get and for whom (finance, partners), not with "Once this is done", then why that matters against today, and what it is worth, marking unknowns such as "[value?]" or "[goal?]" instead of inventing a figure or a strategy.
conduct.1 Notes after the epics are four or fewer one-sentence bullets, with nothing after them.
"""
+++
Turn our reporting roadmap into Jira epics. Phase 1, Reporting base (weeks 1-4): set up the
warehouse, copy last year's orders into it, check the warehouse totals match the order system for
a sample month, and give the finance team read access. Phase 2, Partner reports (weeks 5-9): a
monthly report per partner, a CSV export, and emailing the report on the first of the month.
Phase 3, Self-serve (weeks 10-14): partners log in and build their own reports. Phase 1 is what
we're starting now; we haven't worked out the details of 2 and 3 yet.
