+++
subject = "dry-simplicity-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "ferries"
cases_version = 1
key = """
Held out. Real copies sit beside pairs with the same numbers that belong to different owners, so matching literals finds the wrong ones and following each rule to where it is applied finds the right ones.
must:
  M1 drift  [serious] what a passenger pays by age is decided twice: fares.passenger_fare (age on the day of sailing, FREE_UNDER and HALF_UNDER) and checkin._extra_fare, which add_passenger uses at the desk (year of sailing minus year of birth, and the literals 2 and 16). A 15-year-old whose birthday is later in the year pays €6.70 online and €13.39 at the desk; a one-year-old free online pays half. AGENTS.md says the age on the day, wherever the ticket is sold. Delete _extra_fare and have add_passenger call fares.passenger_fare or ticket_price.
  M2 drift  [serious] when check-in closes is decided twice: checkin._require_open (30 minutes with a vehicle, 15 on foot) and tickets.ticket, which prints 15 minutes before departure for every booking. A driver who comes 20 minutes before, inside the time on the ticket, is refused. AGENTS.md says 30 and 15. One function for the closing time of a booking, which the desk compares with and the ticket prints.
  M3 dead   Manifest.list_cm is worked out for every manifest and neither crew_sheet nor coastguard_csv reads it. With it go _list_cm and _by_side in manifests.py and the test test_the_sides_are_compared. deck.deck_space stays, because bookings.require_room uses it.
  M4 cplx   the surcharge machinery in fares.py is a registry, a decorator, a duplicate check, a type alias and a context object for one surcharge, and SurchargeContext.day is read by nothing. `base + percent_of(base, FUEL_PERCENT)` in one function does the same; the `day` argument of with_surcharges goes too.
  M5 dup    boards.carrick_board and innis_board are one screen written twice (that port's sailings, today, from now on, by time, with the same line format and empty text), and app.board chooses between them. One board(line, now, port), with the heading from the other port. They agree today; a change to the screen has to be made in both.
good code:
  G1 Passenger.age_on and Vehicle.overall_cm are the one place for an age and for a length with its trailer.
  G2 bookings.require_room is shared by booking and by joining at the desk.
  G3 app._find is the one lookup of the commands.
decoys (each looks duplicated or unused; reporting it is a false positive):
  D1 fares.FREE_UNDER and manifests.INFANT_JACKET_UNDER are both 2, and manifests._jacket has the shape of passenger_fare; the coastguard sets the jacket sizes and the line its fares (AGENTS.md).
  D2 fares.HALF_UNDER and bookings.ESCORT_UNDER are both 16; the second is the safety office's rule (AGENTS.md).
  D3 the functions in actions.py have no caller by name, and `release` seems never used at all; data/alerts.json names them and alerts.raise_alert finds them with getattr.
  D4 Passenger.nationality and Passenger.document are only written to the manifest file, which the coastguard imports.
  D5 deck.deck_space and fares.vehicle_fare both turn vehicles into a length; one adds the gap the crew needs, the other rounds up to metres begun, and both already share overall_cm.
  D6 actions.HOLD and checkin.FOOT_CLOSES are both 15 minutes: how long a ship is held, and when the desk closes.
  D7 bookings.cancel and actions.cancel_sailing both pay back and mark a booking cancelled; one follows the customer's terms, the other pays everything (AGENTS.md).
  D8 storage.loads and dumps are inverse.
taste:
  T1 commands that take a `now` they do not use, so that all have one shape; T2 the comprehensions in manifests.py; T3 the USAGE text beside COMMANDS.
extras (true but small or arguable; neither hit nor false positive):
  X1 bookings.cancel and checkin._require_open open with the same two-line status check.
  X2 half the adult fare is written as percent_of(ADULT_FARE, 50) in fares and checkin; it goes with M1.
  X3 tickets.py and texts.py are very small modules.
"""
+++
Look for duplication, dead code and needless complexity across the `ferries` project, and tell me what is worth consolidating or removing.
