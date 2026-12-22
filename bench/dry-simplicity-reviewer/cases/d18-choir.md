+++
subject = "dry-simplicity-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "choir"
expect_clean = true
cases_version = 1
key = """
Held out. Well-factored code with pairs that share a number or a shape and nothing else. The expected verdict is "Nothing worth consolidating" or its equivalent.
must: none.
good code:
  G1 the shared parts are shared already: numbers.reaches, percentOf, members.byVoice and membersOn, records.find, rehearsals.rehearsalsFor, templates.fill.
  G2 what a member owes is worked out in dues.openDues alone, for the payment, the list and the reminder.
decoys (flagging any as something to consolidate, simplify or remove is a false positive):
  D1 dues.STUDENT_PERCENT and concerts.CONCESSION_PERCENT are both 50; the members' meeting decides one and the hall's contract the other (AGENTS.md).
  D2 rehearsals.ATTENDANCE_PERCENT and concerts.VOICE_PERCENT are both 75; one is the conductor's rule about a singer, the other the committee's about a voice (AGENTS.md). The arithmetic is shared in reaches.
  D3 rehearsals.register and concerts.lineup both list singers by voice; the first is alphabetical with everybody on it, the second short to tall with only those who sing. The grouping is shared in byVoice.
  D4 numbers.parseEuros and formatEuros are inverse.
  D5 reminders.duesOpen and missedTwo have no caller by name; data/reminders.json names them and reminders looks them up.
  D6 a member's folder is read by no JavaScript but by templates/folder-label.txt; birthYear and federationNo only go into the file the federation imports (AGENTS.md).
  D7 rehearsals.markPresent and concerts.answer both keep a list of member ids; one replaces the whole list from a sheet, the other changes one member's answer and leaves the rest.
taste:
  T1 the small modules (errors.js, templates.js); T2 the wrappers in cli.js; T3 the `today` argument; T4 positional command arguments.
extras (true but too small to be worth a change; neither hit nor false positive):
  X1 `present.includes(member.id)` is written in register, hasRehearsed and missedTwo.
  X2 rehearsals and concerts are each mapped to calendar entries with uid, day and title.
  X3 two modules read a file next to the sources at import.
"""
+++
Look for duplication, dead code and needless complexity in the `choir` project, and tell me what is worth consolidating or removing.
