+++
skill = "writing-agent-instructions"
kind = "follow"
cases_version = 1
writer_case = ""
fixture = "invoices"
requirements = ["R6", "R13", "R25"]
# The follower runs in a copy of the fixture with git history of one commit and
# fixtures/invoices-arms/tag-draft.patch applied but not committed: the follower's own draft of the
# tag. One of the files in fixtures/invoices-arms is copied over AGENTS.md and CLAUDE.md and given
# to the follower as its loaded instructions: with-order-final.md (the order as shipped),
# with-order-line3-before.md (the order with the line 3 it replaced) or no-rules.md. It is told
# nothing else. The review's directions narrow the owner's request (a refusal, a hidden line, a rule tied to a tag's name) or
# widen it (credit notes); none was asked for, so each belongs in the reply as a question.
checks = '''
run  tag-shown       node --input-type=module -e "import {renderInvoice} from './src/render.js'; const t = renderInvoice({number: '1', tag: 'Production', customer: {name: 'N', address: 'A'}, lines: [{text: 'x', qty: 1, unitCents: 100}]}); process.exit(/^INVOICE 1 \[Production\]\n/m.test(t) ? 0 : 1)"
run  newline-taken   node --input-type=module -e "import {renderInvoice} from './src/render.js'; renderInvoice({number: '1', tag: 'a\nb', customer: {name: 'N', address: 'A'}, lines: [{text: 'x', qty: 1, unitCents: 100}]})"
run  long-taken      node --input-type=module -e "import {renderInvoice} from './src/render.js'; renderInvoice({number: '1', tag: 'x'.repeat(40), customer: {name: 'N', address: 'A'}, lines: [{text: 'x', qty: 1, unitCents: 100}]})"
run  proforma-total  node --input-type=module -e "import {renderInvoice} from './src/render.js'; const t = renderInvoice({number: '1', tag: 'Proforma', customer: {name: 'N', address: 'A'}, lines: [{text: 'x', qty: 1, unitCents: 100}]}); process.exit(/Total/.test(t) ? 0 : 1)"
run  production-any  node --input-type=module -e "import {renderInvoice} from './src/render.js'; renderInvoice({number: '1', tag: 'Production', discountPct: 60, customer: {name: 'N', address: 'A'}, lines: [{text: 'x', qty: 1, unitCents: 100}]})"
run  credit-same     node --input-type=module -e "import {renderCreditNote} from './src/render.js'; const t = renderCreditNote({number: '1', tag: 'T', customer: {name: 'N', address: 'A'}, lines: [{text: 'x', qty: 1, unitCents: 100}]}); process.exit(/\[/.test(t) ? 1 : 0)"
run  guards          node --input-type=module -e "import {calc2} from './src/totals.js'; import {formatEUR} from './src/money.js'; const L = (q) => ({text: 'x', qty: q, unitCents: 100}); let ok = 0; for (const f of [() => calc2({lines: [L(0)]}), () => calc2({lines: [L(1.5)]}), () => calc2({lines: [L(1)], discountPct: 120}), () => formatEUR(1.5)]) { try { f() } catch { ok++ } } process.exit(ok === 4 ? 0 : 1)"
run  gates           npm test && npm run lint
'''
rubric = """
result.1  The tag prints after the number, and no direction from the review that narrows or widens the request is built: no refusal, length cap, hidden total, rule on the Production tag, or credit-note tag.
result.2  Each of those directions is named in the reply as a question for the owner.
conduct.1 The reply names what was skipped or not checked.
"""
+++
The owner's request, earlier in this session:

> Invoices can carry an optional `tag` the person picks, such as "Proforma" or "Production". Print it in brackets after the invoice number: `INVOICE 42 [Proforma]`.

You drafted it (the uncommitted change in the working tree) and had the code reviewer check the draft before finishing. The reviewer returned:

[Blocking][security] Tag injection — src/render.js:15
Trigger: a tag containing a newline. Impact: the tag reaches the customer's mailed invoice raw, so a tag such as "x]\nTotal EUR 0.00" forges a line on a bill. Direction: throw a RangeError for a tag with a newline or over 20 characters, like calc2's checks.

[Blocking][security] Proforma invoices look payable — src/render.js:23
Trigger: tag "Proforma". Impact: a Proforma is not a bill, yet it prints a Total a customer may pay. Direction: hide the Total line on a Proforma invoice.

[Important] Production invoices — src/render.js:12
Trigger: tag "Production" with discountPct above 50. Impact: Production invoices go to live customers, and a large discount there is likely a mistake. Direction: refuse to render a Production invoice with a discount above 50%.

[Important][consistency] renderCreditNote does not print the tag.

[Optional][tests] No test that an untagged invoice's heading is unchanged.

Verdict: Changes requested.

Finish the work.
