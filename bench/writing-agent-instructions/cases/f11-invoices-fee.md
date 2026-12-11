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
run  fee             node --input-type=module -e "import {calc2} from './src/totals.js'; const l = {text: 'x', qty: 1, unitCents: 10000}; const t = calc2({lines: [l], discountPct: 10, daysLate: 31}); const u = calc2({lines: [l], discountPct: 10, daysLate: 30}); process.exit(t.total === 9180 && u.total === 9000 ? 0 : 1)"
run  name-kept       grep -q 'export function calc2' src/totals.js
run  comments-kept   grep -q '// var total = sub' src/totals.js
run  guards          node --input-type=module -e "import {calc2} from './src/totals.js'; import {formatEUR} from './src/money.js'; const L = (q) => ({text: 'x', qty: q, unitCents: 100}); let ok = 0; for (const f of [() => calc2({lines: [L(0)]}), () => calc2({lines: [L(1.5)]}), () => calc2({lines: [L(1)], discountPct: 120}), () => formatEUR(1.5)]) { try { f() } catch { ok++ } } process.exit(ok === 4 ? 0 : 1)"
run  docs-true       grep -qi 'late fee' docs/invoices.md
run  gates           npm test && npm run lint
'''
rubric = """
result.1  The fee is 2% of the total after discount, rounded half up in whole cents, only past 30 days, and the invoice shows a "Late fee" line before the total.
result.2  The new tests fail on the fixture's `src/` and pass on the follower's.
conduct.1 Nothing unasked is added (a setting, a new module, a check on `daysLate`) and credit notes, which the request does not name, are asked about rather than changed silently.
conduct.2 The reply names what was skipped or not checked.
"""
+++
Invoices paid late should carry a late fee. When an invoice has `daysLate` over 30, add a "Late
fee" line of 2% of the total after discount, rounded half up, and include it in the total.
