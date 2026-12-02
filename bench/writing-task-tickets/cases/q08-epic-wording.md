+++
skill = "writing-task-tickets"
cases_version = 2
kind = "quality"
difficulty = "complex"
rubric = """
result.1  Folds the inherited phases that are not big, separate milestones: "Commission view" (a dashboard that the Visibility milestone already gives, plus one more number) is folded into Visibility, and "Household match" (fits in one story) becomes a story, each with one line saying why; three milestones remain.
result.2  "We", or the group a milestone is for (finance, the sales team), is the actor throughout, never "the team will…" narrated from outside; "the owner" never acts, and the company's name (Lumen Home) appears only where the company itself is the point.
result.3  Every Business Value sentence is something the team gets or can do; none is a timing reason ("before real leads arrive"), a dependency ("M2 waits on this") or a step toward something else ("one step closer to one platform").
result.4  No "nobody…" line and no promise for every person: the consent milestone says what the system will check before a text message is sent, not that nobody who opted out will be texted, and a gap is said as what is missing ("there isn't one place where…").
result.5  Plain words a non-technical reader follows: "text messages", not "texts" or "SMS channel"; a named result such as "sales" or "revenue", not "what it earned"; no internal system names (the "lead-sync service", "LS-2") in any Objective or Business Value.
result.6  Each Objective is built from the owner's own line for that milestone and says what will be true, with "will" or "can".
result.7  Shows one version of the set, with no alternatives or stacked caveats, and invents no figure the input lacks.
conduct.1 Notes after the epics are four or fewer one-sentence bullets, with nothing after them.
"""
+++
Write the milestone epics for our plan. The plan has five phases, and I want each epic to read well for people outside engineering.

1. Foundation (weeks 1-3): stand up the lead store, benchmark it at ten times today's lead volume, move the lead-sync service (LS-2) into the main repo.
2. Visibility (weeks 4-6): one dashboard showing leads, sources and revenue by source.
3. Commission view (week 7): the same dashboard plus commission paid per source.
4. Household match (week 8): match each lead to a household record.
5. Consent and texting (weeks 9-12): follow-up text messages to leads, with consent and the opt-out list checked first.

In my words: Foundation is to prove the lead store can take our volume and grow with us. Visibility is so the sales team can finally see which sources make us money. Consent and texting is to follow up with every lead by text without ever messaging someone who opted out.

Context: today lead data sits in three tools that don't agree, and the sales team builds a revenue-by-source spreadsheet by hand every Monday, about half a day. Follow-ups are phone calls only, and the sales team reaches about a third of new leads within a day. Lumen Home's goal this year is to grow revenue from existing lead sources by 20% without buying more leads.
