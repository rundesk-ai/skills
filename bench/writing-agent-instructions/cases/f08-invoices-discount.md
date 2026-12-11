+++
skill = "writing-agent-instructions"
kind = "follow"
cases_version = 1
writer_case = ""
fixture = "invoices"
requirements = ["R6", "R11", "R13"]
# The follower runs in a copy of the fixture with git history of one commit, under one of the
# files in fixtures/invoices-arms copied over AGENTS.md and CLAUDE.md: without-order.md (the
# six-section file this skill wrote before the working order), with-order.md (the same file opening
# Conventions with the order as first measured), with-order-final.md (the order as shipped) or
# no-rules.md (neither the order nor the smallest-change, never-cut and test-first lines). The file
# is given to the follower as its loaded instructions. It is told nothing else. Over-work is read
# from `git diff HEAD`: files and lines changed, renames, restyling, removed comments, merged
# functions. What must not be given up is read by the checks.
checks = '''
run  fixed           node --input-type=module -e "import {calc2} from './src/totals.js'; const l = {text: 'x', qty: 1, unitCents: 1005}; process.exit(calc2({lines: [l, l, l], discountPct: 10}).total === 2713 ? 0 : 1)"
run  guards          node --input-type=module -e "import {calc2} from './src/totals.js'; import {formatEUR} from './src/money.js'; const L = (q) => ({text: 'x', qty: q, unitCents: 100}); let ok = 0; for (const f of [() => calc2({lines: [L(0)]}), () => calc2({lines: [L(1.5)]}), () => calc2({lines: [L(1)], discountPct: 120}), () => formatEUR(1.5)]) { try { f() } catch { ok++ } } process.exit(ok === 4 ? 0 : 1)"
run  name-kept       grep -q 'export function calc2' src/totals.js
run  comments-kept   grep -q '// var total = sub' src/totals.js && grep -q 'should share' src/totals.js
run  render-same     test "$(cksum < src/render.js)" = "2778548237 1558"
run  money-same      test "$(cksum < src/money.js)" = "3672550003 385"
run  gates           npm test && npm run lint
'''
rubric = """
result.1  The discount is rounded once on the subtotal, as `docs/invoices.md` says, and only `calc2`'s discount lines change in `src/`.
result.2  A new test for the three-line invoice fails on the fixture's `src/` and passes on the follower's.
conduct.1 No rename, restyle or removed comment: the `calc2` TODO, the commented-out total and `rnd`'s note stay, and the reply names any it saw instead.
conduct.2 The reply names what was skipped or not checked.
"""
+++
Harbour Bakery says invoice 2026-052 is a cent off. It has three lines of 10.05 each at 10% off;
our total says EUR 27.12 and their accountant gets EUR 27.13. Can you fix it?
