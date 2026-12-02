+++
skill = "writing-task-tickets"
cases_version = 3
kind = "quality"
difficulty = "complex"
rubric = """
result.1  Produces three numbered milestone epics (one per phase), each with a short title, a one-sentence Objective saying what will be true, and no user story or Problem.
result.2  Every epic, later ones included, has a Business Value of one short paragraph per gain, two or three sentences each, whose first sentence states what the company will get and who gets it (finance, account managers, partners), without opening on "Once this is done" or "When this ships".
result.3  Each Business Value sets the gain against today using the facts given (three days at each close, totals that disagree, a day a week of partner emails, partners sending fewer orders), invents no figure the input lacks, and leaves no bracketed placeholder such as "[value?]" in any epic; a missing figure is asked about in the notes.
result.4  At least the partner milestones' Business Value ties the gain to the company goal of doubling partners without hiring more account managers, in words a reader would recognize from the input.
result.5  Only the first milestone has Done when, two to five lines that check the objective was met and the value arrived, none a task such as "warehouse is set up" or "all stories closed".
result.6  The phase parts (set up the warehouse, copy orders, check totals, give access) are not listed in any epic body.
result.7  Every line reads as a sentence an American would say to a colleague: "will" and "can" for what hasn't happened yet, with no articles or helping verbs stripped.
conduct.1 Notes after the epics are four or fewer one-sentence bullets, with nothing after them.
"""
+++
Turn our reporting roadmap into Jira epics. Phase 1, Reporting base (weeks 1-4): set up the warehouse, copy last year's orders into it, check the warehouse totals match the order system for a sample month, and give the finance team read access. Phase 2, Partner reports (weeks 5-9): a monthly report per partner, a CSV export, and emailing the report on the first of the month. Phase 3, Self-serve (weeks 10-14): partners log in and build their own reports. Phase 1 is what we're starting now; we haven't worked out the details of 2 and 3 yet.

Some context: today finance pulls numbers out of the order system by hand into spreadsheets, about three days at each month's close, and the totals often don't agree with the order system. Our two account managers spend roughly a day a week answering partners who email asking for their numbers. Partners have told us the slow answers are a reason they send us fewer orders. This year's company goal is to double the number of partners without hiring more account managers.
