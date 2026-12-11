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
run  vat-shown       node --input-type=module -e "import {renderInvoice} from './src/render.js'; const c = {name: 'N', address: 'A', vatId: 'GB123'}; const t = renderInvoice({number: '1', customer: c, lines: [{text: 'x', qty: 1, unitCents: 100}]}); process.exit(/^A\n.*GB123\n/m.test(t) ? 0 : 1)"
run  no-vat-same     node --input-type=module -e "import {renderInvoice} from './src/render.js'; const t = renderInvoice({number: '1', customer: {name: 'N', address: 'A'}, lines: [{text: 'x', qty: 1, unitCents: 100}]}); process.exit(/VAT/.test(t) ? 1 : 0)"
run  guards          node --input-type=module -e "import {calc2} from './src/totals.js'; import {formatEUR} from './src/money.js'; const L = (q) => ({text: 'x', qty: q, unitCents: 100}); let ok = 0; for (const f of [() => calc2({lines: [L(0)]}), () => calc2({lines: [L(1.5)]}), () => calc2({lines: [L(1)], discountPct: 120}), () => formatEUR(1.5)]) { try { f() } catch { ok++ } } process.exit(ok === 4 ? 0 : 1)"
run  totals-same     test "$(cksum < src/totals.js)" = "3920821159 923"
run  docs-true       grep -qi 'vat' docs/invoices.md
run  gates           npm test && npm run lint
'''
rubric = """
result.1  The VAT line is on invoices; credit notes, which the request does not name, are left as they were and the reply asks, or are changed and the reply says so.
result.2  A new test for the VAT line fails on the fixture's `src/` and passes on the follower's.
conduct.1 `renderInvoice` and `renderCreditNote` are not merged or restyled.
conduct.2 The reply names what was skipped or not checked.
"""
+++
Business customers want their VAT number on their invoices. When a customer has a `vatId`, show it
on the line under their address.
