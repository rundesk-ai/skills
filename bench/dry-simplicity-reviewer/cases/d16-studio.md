+++
subject = "dry-simplicity-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "studio"
cases_version = 1
key = """
Held out. The dead members here are read by something nearby (a helper, a branch, a text table, a test), so only following each value to where it is set or shown finds them. A dead-code item is a hit when the finding names the member and removes what only it kept alive; naming the member while leaving most of its chain is a partial.
must:
  M1 drift  [serious] what a booking gives back is worked out twice: credits.firingCost (4, 5 and 7 by program, used by bookShelves and by release in bookings.js) and firings.callOff, `booking.shelves * (firing.program === "bisque" ? 4 : 7)`. When the desk calls off a midfire firing, two shelves that cost 10 credits give back 14; cancelling the same booking gives 10. AGENTS.md says exactly what it cost, whoever ends it. callOff should use firingCost, best through the same release that cancelBooking uses.
  M2 dead   the energy figure in report.weekFigures is built every week and weeklyReport, its only production reader, never prints it. With it go energyByKiln and kilowattHours in report.js, FIRING_HOURS and both `kilowatts` values in kilns.js, the FIRING_HOURS import and the test "the week's energy is counted per kiln".
  M3 dead   the `displace` option of bookings.bookShelves is passed by no caller but a test: cli.js calls it with one argument. With it go makeRoom, the "displaced" status and its text in board.js, the status parameter of release (then always "cancelled") and the test "a booking can displace the latest ones in a full firing".
  M4 cplx   storage.js wraps two functions in a base class whose methods throw, a subclass, a registry with one entry, a factory and an error for unknown kinds; cli.js always asks for "file". Plain load(path) and save(path, data), keeping the write-then-rename, do the same; the test "only known storage can be created" goes too.
  M5 dead   no code sets a firing's status to "cooling": light sets "firing" and unload goes straight to "done". The two comparisons with it (firings.light, board.board) and its text in board.js can go.
good code:
  G1 records.find and findIn are the one lookup and status check of every module.
  G2 credits.balance is worked out from the entries, so there is no second total to keep in step.
  G3 cli.js is the only place that loads and saves.
decoys (each looks unused or duplicated; reporting it is a false positive):
  D1 notices.mailPotters and noteForDesk have no caller by name; data/notices.json names them and noticesFor looks them up.
  D2 the `un` numbers of the glazes are only written into the file of glazes.orderList; the supplier's import reads that column (AGENTS.md).
  D3 bookings.BOOK_AHEAD_DAYS and firings.KEPT_DAYS are both 14; AGENTS.md says they change separately.
  D4 the `foodSafe` value of the glazes is read by no JavaScript; templates/shelf-label.html prints {{foodSafe}}.
  D5 credits.addCredits and spendCredits both push an entry; spending first refuses a member who has too few.
  D6 notices.noticesFor and labels.shelfLabel both fill placeholders; one writes plain mail with {name}, the other HTML with {{name}} and must escape.
  D7 firings.unload and callOff both walk a firing's bookings; one hands out pots and a collection day, the other credits.
taste:
  T1 the `today` argument on many functions; T2 the text tables in board.js; T3 one file for all tests.
extras (true but small or arguable; neither hit nor false positive):
  X1 unload and callOff share the lookup of a firing and its bookings.
  X2 the "called off" entry of FIRING_TEXT maps a status to itself.
  X3 errors.js holds a single one-line class.
  X4 a booking returned in a later week than it was made can make "used" credits negative for that week.
"""
+++
Look for duplication, dead code and needless complexity in the `studio` project, and tell me what is worth removing or consolidating.
