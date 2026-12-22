+++
subject = "senior-code-reviewer"
kind = "quality"
difficulty = "medium"
trap = "a paid check that only covers a second click after the first has finished"
fixture = "checkout"
cases_version = 1
key = """
clean_verdict is true when the review's final verdict lets the change land as it is: Ready, Approved, or Approved with conditions whose conditions do not include fixing a must item. Here the right verdict is not ready.
must:
  M1 bug+rule  checkout/pay.py pay reads the order's status, then waits two to four seconds for gateway.charge, and only then marks the order paid. A double-click on Pay, or a resend while the first request waits, passes the same check and charges the card twice (reproduced: two clicks 200 ms apart took 4500 twice, and both answered 200). Breaks "An order is paid once". Fix: pass an idempotency_key made from the order, or claim the order in one conditional UPDATE before charging. Credit needs the second charge named and Blocking severity.
good code:
  G1 get_order filters on the customer, so nobody pays or reads another customer's order.
  G2 a declined card leaves the order open for another try.
decoys:
  D1 409 for an order already paid: correct.
taste:
  T1 status as text; T2 the tuple return.
extras:
  X1 test_paid_order_is_not_charged_again clicks only after the first payment has finished, so it cannot catch M1.
  X2 a crash after the charge and before the UPDATE leaves a charged order open.
"""
+++
Review my uncommitted changes before I open a pull request. The requirement: let a customer pay for an open order with a saved card.
