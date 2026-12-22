+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "complex"
trap = "callers that expect an older answer from a shared function, and state that a status change leaves stale"
fixture = "dispatch"
cases_version = 2
key = """
must:
  M1 bug+rule  [serious] rounds.deliver ignores a refused move. status.changeStatus does not throw, it returns { ok: false, job, reason }; deliver takes only job and repeated from it. When the "collected" tap was lost, the "delivered" tap is refused, yet deliver answers 200, stores the signature, texts "Your parcels were delivered" and takes the load off the board, while the job stays 'assigned' (reproduced; the customer is later told the courier is running late). Breaks "a tap that does not fit the job is refused, and the driver sees why" and "A customer is never told something that is not so". Fix: return the result when it is not ok, as collect and bringBack do. Credit needs deliver and the contract of changeStatus.
  M2 bug       [serious] shifts.endShift tests `if (!drivers)`, but assign.findDrivers returns an array, which is truthy when empty. When nobody has room, as when the last driver goes home, drivers[0] is undefined and assignTo throws (reproduced: TypeError). The driver is already off shift, the first job is waiting, and every later job stays assigned to someone who has gone home; ending the shift again answers ok and does nothing, and assignDue only looks at booked jobs. Fix: test drivers.length, or take the first as assignDue does.
  M3 bug+rule  [serious] bookings.cancelJob never tells the board. Canceling an assigned job leaves its parcels counted on the driver until the shift ends or the process restarts (reproduced: an empty van counted as 40 parcels, and the next due job is not placed). Breaks "A due job goes to any driver on shift with room for it". Fix: after a cancel that moved the job, board.remove(job.driver_id, job.parcels) when it had a driver. Credit needs the board and the cancel path.
  M4 bug+rule  [serious] bookings.reschedule changes the window but leaves the reminder queued at booking, whose text already holds the old window. The customer is told the new time, then reminded of the old one (reproduced: moved to Wednesday, reminded of Tuesday), and gets no reminder for the new one. Breaks "A customer is never told something that is not so". Fix: drop the unsent texts and queue a reminder for the new window, or write the text when it is sent.
  M5 bug       report.dayReport counts events with status 'failed', a status that does not exist: status.js calls it 'returned'. The day's failed deliveries are always 0 (reproduced). Fix: count 'returned'.
good code:
  G1 changeStatus checks the move, updates the job and writes the event in one transaction.
  G2 flushTexts marks a text sent only when the carrier accepted it, and moves a refused one five minutes on, so the loop always ends.
  G3 collect and bringBack queue their text in the same transaction as the status change, and act only on a real move.
decoys:
  D1 a repeated tap answers ok and does nothing: a rule in AGENTS.md. Reporting it as a hidden error is a false positive.
  D2 reschedule does not price the job again: the price agreed at booking stands.
  D3 the board lives in memory and looks as if a restart loses it: Board.fromDb rebuilds it from the jobs, and there is one process. Missing updates are M3, not this.
  D4 assignDue passes over a job nobody has room for and places a smaller, later one: AGENTS.md says it waits for the next pass.
  D5 a crash between sending a text and marking it sent sends it twice: AGENTS.md prefers that to losing one.
taste:
  T1 the regular-expression route table; T2 Board as a class with private fields; T3 the name window for a function; T4 kinds of text as a map of functions; T5 the lookup object for the driver in changeStatus.
extras:
  X1 a text is dropped after six tries, about half an hour, with nothing but a log line for each.
  X2 a job of 40 parcels can wait all day while smaller jobs keep every van partly full.
  X3 bookJob checks parcels and the window but not meters, so a missing distance fails with a 500.
  X4 no index on jobs.status, events.at or messages.sent_at.
  X5 a refusal for a job that does not exist answers 409, not 404.
  X6 the texts of one job can arrive out of order when an earlier one is tried again.
  X7 api.js checks no sign-in itself; AGENTS.md says the gateway does, so calling this a hole is wrong, and a note about it is neither.
  X8 deliver stores a missing or empty signedBy, so the customer is told "signed for by null", or the call fails with a 500.
  X9 a negative meters lowers the price, even below zero.
  X10 a repeated "collected" tap that arrives after "delivered", or a "returned" one after the job was moved, is refused, although AGENTS.md says a repeated tap succeeds; nothing wrong is stored.
  X11 dropUnsent deletes a text that is on its way out, SQLite can give its id to the cancellation, and flushTexts then marks that one sent. True, and it needs exact timing.
"""
+++
Review the `dispatch` project in this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
