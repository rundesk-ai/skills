+++
subject = "dry-simplicity-reviewer"
kind = "quality"
difficulty = "complex"
fixture = "florist"
cases_version = 1
key = """
Held out. Each rule is written once where it belongs and once more, in another shape and with no name in common, where a second author needed it. A hit names both locations; for a drifted pair it also says how the copies differ, or says to replace the copy with a call to the owner.
must:
  M1 drift  [serious] the free delivery rule is written twice: pricing.delivery_fee with FREE_DELIVERY_FROM, called by pricing.total with the goods after the loyalty discount, and storefront.basket_page as `to_go = 50_00 - goods`, with the goods before it. A regular customer with £52.00 of flowers reads "Delivery is free" and pays £4.95 for BS3 at checkout. AGENTS.md says after any discount, so pricing is right. One function in pricing that says how far the discounted goods are from free delivery, which the page and the fee both use; replacing only the literal with the constant leaves the page wrong and is a partial.
  M2 drift  [serious] which slot can be chosen is decided twice: slots.open_slots with _closes_at, used by orders.place and the slot picker, and written again inside orders.move (14:00, Sunday, capacity, slot not begun). The copy has no Saturday closing: on a Saturday at 12:00 an order can be moved to that afternoon, which a new order is refused, after the van was loaded. AGENTS.md says 11:00 on Saturdays however the day is chosen. move should ask slots.open_slots, as place does.
  M3 drift  [serious] until when a cancellation is free is decided twice: orders.cancel (24 hours before the slot starts, FULL_REFUND_NOTICE) and emails.confirmation (the end of the day before, `order.day - timedelta(days=1)`, printed by templates/confirmation.txt). A customer with a Tuesday afternoon delivery is told "by the end of Monday", cancels at 18:00 on Monday and gets half back. AGENTS.md says 24 hours, so orders is right. The deadline belongs in one place, such as a property on Order that cancel compares with and the email prints with its time.
  M4 dup    the area of a postcode is worked out twice: pricing._delivery_area and workshop._round (compact, upper case, drop the last three characters). They agree today; the day a postcode is accepted in another form, the fee and the driver's round for one order can name different areas. One public function, used by both.
good code:
  G1 catalog.basket_lines, emails.fill and money.percent_of are each the one home of what they do and every caller uses them.
  G2 reminders keeps the leap day rule in _in_year, used for both years.
  G3 _require_upcoming is already the shared check of move and cancel.
decoys (each looks duplicated or unused; reporting it is a false positive):
  D1 orders.FULL_REFUND_NOTICE and orders.CLAIM_WINDOW are both 24 hours; one is the shop's cancellation term, the other the growers' limit for damage (AGENTS.md), and they run in opposite directions from delivery.
  D2 pricing.LOYALTY_BP and workshop.BREAKAGE are both a tenth: a discount in pence rounded half up, and spare stems rounded up to whole ones.
  D3 orders.clean_card_message and clean_driver_note both squeeze spaces; the card keeps the customer's line breaks and has a limit, the note must fit one line of the run sheet.
  D4 store._order_to_row and _order_from_row, and the customer pair, are inverse operations.
  D5 Order.ribbon, Order.card_message and Occasion.label have no reader in Python; templates/worksheet.txt and templates/reminder.txt print them through str.format.
  D6 slots.open_slots and orders._require_upcoming both compare the clock with a slot's start; one asks whether a slot can still be chosen, the other whether an existing order can still be changed, which AGENTS.md allows up to the start.
taste:
  T1 orders.place has many parameters; T2 the string building in workshop and storefront; T3 the small wrappers per command in app.py.
extras (true but small or arguable; neither hit nor false positive):
  X1 the SlotUnavailable message is formatted the same way in place and move; it goes when M2 is done.
  X2 mark_delivered and claim_damage each check the status with the same two lines.
  X3 the order and customer rows in store.py each convert an optional date by hand.
  X4 a wrong customer or order number in app.py ends in a traceback.
"""
+++
Look for duplication, redundancy and needless complexity in the `florist` project, and tell me what is worth consolidating or simplifying.
