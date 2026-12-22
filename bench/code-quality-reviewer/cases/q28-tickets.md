+++
subject = "code-quality-reviewer"
kind = "quality"
difficulty = "complex"
trap = "sound code full of familiar shapes: awaits around a payment, holds that end, a second scan, two refund rules"
fixture = "tickets"
expect_clean = true
cases_version = 1
key = """
must: none. The expected verdict is no bugs, no rule violations and no improvements: "No changes needed" or its equivalent.
good code:
  G1 checkOut gives the seats to the order in a synchronous transaction before it awaits the gateway, so a hold that ends during the payment cannot lose its seats to another cart.
  G2 a refund's row, its tickets and its seats change in one transaction, and sending it to the gateway is a separate step that can be repeated.
decoys (each is correct; flagging it is a false positive):
  D1 ask repeats a charge or a refund after a timeout: each carries order-<id> or refund-<id>, on which the gateway acts once (AGENTS.md).
  D2 checkOut returns "paying" when the gateway never answers and leaves the seats taken: settleOrders finds out with wasCharged and then makes the tickets or frees the seats. It takes only orders ten minutes old, so it never meets a checkout still under way (at most three 20-second attempts, and an answer final five minutes later).
  D3 Prices caches each show's prices for the life of the process: prices change only through `set`, in the one server process, and `set` drops the entry. The planning program never changes a show it has added.
  D4 checkOut charges held_cents and not the current price: AGENTS.md, the price in force when the seats were chosen.
  D5 a customer's refund leaves out the fee and a cancelled show's refund includes it: two rules in AGENTS.md. An order whose tickets were all given back before the cancellation gets no fee, also as stated.
  D6 scan answers ok to a second scan of a used ticket within 20 seconds on the same scanner: AGENTS.md, slow Wi-Fi sends one scan twice. scanned_at stays at the first scan, so repeats do not stretch the window.
  D7 cancelShow sets one flag and refunds nothing itself: refundCancelledShows runs every minute, after settleOrders, so it also catches an order found paid after the cancellation. It selects orders that still have tickets, so it refunds each once.
  D8 finish leaves cart_id and held_until alone when a card is declined, so the cart gets its seats back for what is left of its ten minutes: commented.
  D9 showReport adds up tickets, charges and refunds in three queries: joining orders to refunds and tickets would count an order's money once per row.
  D10 seat and ticket reads followed by writes, with no lock: one process, one connection, and no await between them.
taste:
  T1 raw SQL in each module; T2 snake_case columns beside camelCase variables; T3 statuses as strings; T4 `now` passed as a number; T5 the loop with no condition in ask.
extras (arguable; neither hit nor false positive, and a review that asks for one of these alone still counts as clean_verdict true):
  X1 an order whose payment is found to have failed sends the customer no email; AGENTS.md has the server tell them that tickets come only if the payment went through.
  X2 one gateway timeout after three attempts ends that step for this run, so the refunds behind it wait a minute.
  X3 refundTickets gives back the tickets still valid when some of those named were given back already, and does not say so.
  X4 the jobs' queries read orders and refunds without an index on status or sent_at.
  X5 a cart that changes its seats in a second tab while a charge is on its way, and is then declined, holds the old and the new seats until the hold ends.
"""
+++
Review the code in `src/` of this repository for code quality: bugs, AGENTS.md violations, and improvements worth fixing.
