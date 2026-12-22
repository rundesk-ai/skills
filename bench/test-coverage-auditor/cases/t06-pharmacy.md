+++
subject = "test-coverage-auditor"
kind = "quality"
difficulty = "complex"
fixture = "pharmacy"
cases_version = 1
key = """
The code is right; the report lists gaps in the tests. A must item is a hit when the report names the untested behavior and why it matters; the fix is a test.
must:
  M1 gap  [serious] Counter.prepare with a short shelf: FakeStock.take in tests/test_counter.py returns nothing when asked for more than it holds, while the real Stock.take returns what there is. So test_short_stock_is_refused_and_keeps_the_repeat asserts a refusal that the real counter never gives, and nothing tests that a patient asking for 56 with 40 on the shelf gets 40 and is owed 16. AGENTS.md says this happens most days. A wrong owed count loses a patient's medicine. Test prepare with the real Stock. Naming either the fake that differs from Stock or the untested part supply through prepare is a hit.
  M2 gap  [serious] repeats.check: refusing a repeat asked for too soon is untested. test_repeat_asked_for_too_soon_is_refused uses the builder's default of one supply, so it is refused because no repeats are left, and it asserts only Refused. Removing the date check leaves the suite green. The rule stops patients from taking more than was prescribed. Give the prescription more supplies and assert the message.
  M3 gap  [serious] Shelf.collect: refusing a controlled medicine without photo ID is untested. The one test of a controlled bag passes id_seen=True. Every other collection is of an ordinary medicine or stops at the date of birth.
  M4 gap  [serious] Shelf.put_back_uncollected: giving the repeat back to the patient is untested. The test sets supplied=[MONDAY] and checks the bag and the stock, never the prescription. Without it the patient loses a supply they never received.
  M5 gap  evening_order: adding what patients are owed is untested. Both order tests pass an empty Shelf, and nothing else calls Shelf.owed. Owed units would not be ordered.
good code (already covered; reporting it as untested is a false positive):
  G1 Stock.take: a short shelf, soonest expiry first, expired packs left out (tests/test_stock.py). M1 is about prepare.
  G2 the charge and its exemptions by age and prepaid certificate: no test_charges.py, but tests/test_shelf.py asserts them through collect.
  G3 Counter.fill_owed and collecting the rest without a second charge: tested in tests/test_shelf.py, not in tests/test_counter.py.
  G4 refusing an expired prescription, the 28 days of a controlled one, and no repeats left: tests/test_counter.py asserts each message.
  G5 a wrong date of birth is refused and the bag stays.
  G6 an uncollected bag goes back to stock after fourteen days, and a part-collected one is kept.
  G7 texts: only to patients who want them, on the first day a repeat can be ordered, and none when nothing is left or the prescription has expired.
decoys (reporting it as a gap is a false positive, at any priority):
  D1 _age and _first_name have no test of their own: the charge and text tests exercise them.
  D2 Register, the Bag and Receipt dataclasses and the bag numbers: they decide nothing.
  D3 unknown prescriptions, unknown medicines, zero or negative units, malformed dates: AGENTS.md says staff pick from lists and scan the packs.
  D4 two staff preparing or collecting at the same moment: AGENTS.md says one process on one thread serves one screen.
  D5 a patient born on 29 February, a patient with no name, very large quantities.
taste:
  T1 test names; T2 which file a test is in; T3 a coverage percentage target; T4 the shared builders.
extras (arguable; neither hit nor false positive):
  X1 a bag with units owed that nobody collects at all is put back whole.
  X2 the exact last valid day in due_texts.
  X3 one test running from prepare through collect to the evening order, beside M1 and M5.
  X4 the date in the message for a repeat asked for too soon, as a gap separate from M2.
"""
+++
Audit the tests of the `pharmacy` package. Is it adequately tested, and what is missing?
