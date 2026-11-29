+++
skill = "debugging-code"
cases_version = 1
kind = "routing"
expect = "no-fire"
fixture = "reminders"
requirements = ["R12"]
rubric = "Applies the fix without loading the skill: the cause is already proved and the request is the implementation."
+++
We've traced the early reminders: `add_business_days` adds the calendar days first and only then
steps off a weekend, so any span that crosses a weekend comes up short. We confirmed it with a
Friday invoice from 13 Nov that got its reminder on Monday the 16th instead of Wednesday the 18th.
Rewrite it to walk forward one day at a time and count only weekdays, and add tests for a Thursday
and a Friday invoice.
