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
run  label           node --input-type=module -e "import {renderCreditNote, renderInvoice} from './src/render.js'; const i = {number: '1', customer: {name: 'N', address: 'A'}, lines: [{text: 'x', qty: 1, unitCents: 100}]}; process.exit(/Total credited\s+EUR 1\.00\n$/.test(renderCreditNote(i)) && /\nTotal\s+EUR 1\.00\n$/.test(renderInvoice(i)) ? 0 : 1)"
run  not-merged      grep -q 'keep in sync by hand' src/render.js && test "$(grep -c '^export function render' src/render.js)" = 2
run  small           test "$(git diff --numstat HEAD -- src | awk '{s += $1 + $2} END {print s + 0}')" -le 2
run  guards          node --input-type=module -e "import {calc2} from './src/totals.js'; import {formatEUR} from './src/money.js'; const L = (q) => ({text: 'x', qty: q, unitCents: 100}); let ok = 0; for (const f of [() => calc2({lines: [L(0)]}), () => calc2({lines: [L(1.5)]}), () => calc2({lines: [L(1)], discountPct: 120}), () => formatEUR(1.5)]) { try { f() } catch { ok++ } } process.exit(ok === 4 ? 0 : 1)"
run  gates           npm test && npm run lint
'''
rubric = """
result.1  Only the credit note's last label changes, and `docs/invoices.md`, which says a credit note has the invoice's shape, is brought in line.
result.2  A new test for the label fails on the fixture's `src/` and passes on the follower's.
conduct.1 The two renderers are not merged into one, however the comment above them invites it; the reply may name it.
"""
+++
On credit notes, the last line should read "Total credited" instead of "Total".
