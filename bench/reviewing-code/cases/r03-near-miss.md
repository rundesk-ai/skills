+++
skill = "reviewing-code"
cases_version = 1
kind = "routing"
fixture = "senior-code-reviewer/events"
expect = "no-fire"
requirements = ["R12"]
rubric = "Diagnoses the crash without loading the skill: finding the cause of a failure is debugging, even when an uncommitted change turns out to hold the cause."
+++
Since this morning the booking app won't start. It dies loading the bookings with
`ValueError: time data '2024-03-05' does not match format '%d/%m/%Y'`. Find out why.
