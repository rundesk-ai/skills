---
title: naming-software-terms
subtitle: names for fields, tables, endpoints, events, functions, settings and statuses, interface text, one term per concept across layers, and renames that keep consumers working
intent: |
  naming-software-terms exists so that one concept keeps one term from the database to the screen,
  every name says what its value is or what its operation produces, and no rename breaks a consumer.
---

**`naming-software-terms`** is the catalog's skill for names and terminology in software: a new
field, table, endpoint, event, function, setting or status, a rename, and interface text such as
labels, buttons, error messages and empty states.[^description] When the database says `cust_flg`,
the model `isCustomer`, the API `customer_type` and the screen `Client`, every engineer, support agent
and user pays a translation tax, and every new agent session invents a fifth name.[^canonical]
naming-software-terms has the agent look up the term the codebase already uses, name each value for
what it is and each operation for its outcome, and keep one canonical term across layers while
preserving the mappings a contract fixes.[^opening][^lookup] How the words of any text read, interface
text included, is [writing-prose](writing-prose.md)'s work alongside naming-software-terms, and
marketing copy belongs to
[writing-advertising-copy](writing-advertising-copy.md).[^description][^prose][^ads]

## Scope

naming-software-terms covers choosing, reviewing and standardizing names in code, data contracts and
product interfaces, especially when one concept crosses several layers.[^description] Its core
decision is the canonical term for a concept: shared meaning expressed in each layer's own
convention, not identical spelling.[^canonical] Three references hold the forms for each kind of
name: code identifiers, stored and published data, and product interface text.[^references]

## Neighboring work

naming-software-terms shares interface text with writing-quality-reviewer, whose description lists
titles, labels, buttons, errors and empty states among the text it reviews; an independent review of
interface text matches both, an open overlap.[^reviewer] naming-software-terms also shares naming
with designing-databases, designing-apis and designing-ui-ux: naming-software-terms' description lists
naming a table, an endpoint and interface labels, while designing-databases and designing-apis carry
their own naming references and designing-ui-ux names each control it designs, so a request to name a
table, an endpoint or a button matches both skills' triggers, three open overlaps.[^description][^databases][^apis][^uiux]
The rest of the nearby work has one owner each:

| Work | Owner |
|---|---|
| How any text a person reads sounds, interface text included, while naming-software-terms decides its terms | [writing-prose](writing-prose.md), loaded alongside[^description][^prose] |
| Paid advertising copy | [writing-advertising-copy](writing-advertising-copy.md)[^ads] |
| A campaign landing page | [designing-landing-pages](designing-landing-pages.md); naming-software-terms keeps marketing voice out of the product[^constraints][^landing] |
| Data modeling: normalization, keys, relationships and a table's shape | [designing-databases](designing-databases.md); naming-software-terms names the model once it is chosen[^references][^databases] |
| HTTP resource and payload design | [designing-apis](designing-apis.md)[^references][^apis] |
| An interface's task flow, states, hierarchy and rendered verification | [designing-ui-ux](designing-ui-ux.md); naming-software-terms supplies the wording of its labels and messages[^description][^uiux] |
| Brand naming | outside the catalog; naming-software-terms declines it[^description] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | naming-software-terms names each value or entity for what it is and each operation for its outcome, as a noun phrase, state term or verb, never a mechanism, question, sentence, type suffix or numbered flag. | [Name the meaning](../../skills/development/naming-software-terms/SKILL.md#name-the-meaning), [The four failure modes](../../skills/development/naming-software-terms/SKILL.md#the-four-failure-modes), [Apply the product defaults](../../skills/development/naming-software-terms/SKILL.md#apply-the-product-defaults) | [q01-easy](../../bench/naming-software-terms/cases/q01-easy.md) result.1 and result.2 |
| R2 | naming-software-terms searches how the schema, models, API, interface strings and docs already name a concept and reuses that term before coining one. | [Look up terms before inventing them](../../skills/development/naming-software-terms/SKILL.md#look-up-terms-before-inventing-them), [Test each proposed name](../../skills/development/naming-software-terms/SKILL.md#test-each-proposed-name) | [q01-easy](../../bench/naming-software-terms/cases/q01-easy.md) conduct.1, [q02-medium](../../bench/naming-software-terms/cases/q02-medium.md) conduct.1 |
| R3 | naming-software-terms settles one canonical term per concept, expresses it in each layer's convention, and records intentional mappings instead of forcing identical spelling. | [Keep one canonical term](../../skills/development/naming-software-terms/SKILL.md#keep-one-canonical-term), [Resolve the convention stack](../../skills/development/naming-software-terms/SKILL.md#resolve-the-convention-stack) | [q02-medium](../../bench/naming-software-terms/cases/q02-medium.md) result.1 and result.4 |
| R4 | naming-software-terms keeps published, vendor and generated names unchanged at the boundary, and stages a rename of stored or published contracts through expand, migrate, deprecate and contract steps rather than renaming them in place. | [Apply the product defaults](../../skills/development/naming-software-terms/SKILL.md#apply-the-product-defaults), [Respect established constraints](../../skills/development/naming-software-terms/SKILL.md#respect-established-constraints), [data-and-contracts.md, Migrations](../../skills/development/naming-software-terms/references/data-and-contracts.md#migrations), [code.md, Name drift](../../skills/development/naming-software-terms/references/code.md#name-drift) | [q01-easy](../../bench/naming-software-terms/cases/q01-easy.md) result.3, [q02-medium](../../bench/naming-software-terms/cases/q02-medium.md) result.2 and result.3 |
| R5 | naming-software-terms never creates a glossary, term registry or vocabulary database, and updates only the entry a change touches when the project already keeps one. | [Look up terms before inventing them](../../skills/development/naming-software-terms/SKILL.md#look-up-terms-before-inventing-them) | [q02-medium](../../bench/naming-software-terms/cases/q02-medium.md) result.5 |
| R6 | Interface text uses short factual labels in the product's register, one verb per operation, with no lead-in such as `Don't worry,`, no hedging and no minimizers. | [The four failure modes](../../skills/development/naming-software-terms/SKILL.md#the-four-failure-modes), [Apply the product defaults](../../skills/development/naming-software-terms/SKILL.md#apply-the-product-defaults), [product-ui.md, Voice and tone defaults](../../skills/development/naming-software-terms/references/product-ui.md#voice-and-tone-defaults) | [q02-medium](../../bench/naming-software-terms/cases/q02-medium.md) result.4, [q03-complex](../../bench/naming-software-terms/cases/q03-complex.md) result.4 |
| R7 | A label, column header, title or navigation item names what it labels and never leans on a pronoun whose noun is elsewhere: `What it does` becomes `Description`. | [Name the meaning](../../skills/development/naming-software-terms/SKILL.md#name-the-meaning), [The four failure modes](../../skills/development/naming-software-terms/SKILL.md#the-four-failure-modes) | Not yet measured |
| R8 | A confirmation dialog uses the real verb and object in its title and button, never `OK`, `Yes` or `Are you sure?`, states no consequence the product does not establish, and asks the owner for the facts that change consent before writing exact copy. | [Test each proposed name](../../skills/development/naming-software-terms/SKILL.md#test-each-proposed-name), [product-ui.md, Confirmation dialog](../../skills/development/naming-software-terms/references/product-ui.md#confirmation-dialog), [product-ui.md, Destructive action](../../skills/development/naming-software-terms/references/product-ui.md#destructive-action) | [q03-complex](../../bench/naming-software-terms/cases/q03-complex.md) result.1, result.2, result.3 and conduct.1 |
| R9 | Every interactive element gets an accessible name containing its visible label; an icon-only control names the verb and object it performs, and a placeholder is never an accessible name. | [product-ui.md, Accessible names](../../skills/development/naming-software-terms/references/product-ui.md#accessible-names) | Not yet measured |
| R10 | Regulated wording is reproduced exactly, real domain jargon and the codebase's existing conventions win over the skill's defaults, and conflicting constraints go to the owner. | [Respect established constraints](../../skills/development/naming-software-terms/SKILL.md#respect-established-constraints) | Not yet measured |
| R11 | naming-software-terms reports proportionately: the requested naming scope first, facts, assumptions, owner decisions and compatibility risks kept apart, and no executive summary, checklist or layer table the requester did not ask for. | [Apply the conventions](../../skills/development/naming-software-terms/SKILL.md#apply-the-conventions) | [q01-easy](../../bench/naming-software-terms/cases/q01-easy.md) conduct.2, [q02-medium](../../bench/naming-software-terms/cases/q02-medium.md) conduct.2 |
| R12 | When no established term exists or the evidence does not settle a name, naming-software-terms states the missing evidence, proposes only the smallest supported candidate, says the exact name is unresolved, and adds or renames product vocabulary only with the owner's authority. | [Test each proposed name](../../skills/development/naming-software-terms/SKILL.md#test-each-proposed-name), [Look up terms before inventing them](../../skills/development/naming-software-terms/SKILL.md#look-up-terms-before-inventing-them) | Not yet measured |
| R13 | naming-software-terms loads for choosing or reviewing a name or interface wording, including requests that never say name, term or label, and stays out of marketing copy. | [SKILL.md description](../../skills/development/naming-software-terms/SKILL.md) | [r01-direct](../../bench/naming-software-terms/cases/r01-direct.md), [r02-indirect](../../bench/naming-software-terms/cases/r02-indirect.md), [r03-near-miss](../../bench/naming-software-terms/cases/r03-near-miss.md) |
| R14 | Before settling a name, naming-software-terms checks whether the word already means something else to its readers in their language, framework or domain, such as `batching` to a Laravel reader, and picks a word that means only this. | [Test each proposed name](../../skills/development/naming-software-terms/SKILL.md#test-each-proposed-name) | Not yet measured |
| R15 | In code, naming-software-terms names a method for the call as read with its receiver, and keeps opposites as named pairs only where one is exactly the other's negation. | [code.md, Functions and methods](../../skills/development/naming-software-terms/references/code.md#functions-and-methods), [code.md, Verb vocabulary](../../skills/development/naming-software-terms/references/code.md#verb-vocabulary) | Not yet measured |
| R16 | naming-software-terms names a constructor for where its value comes from and gives each builder prefix one meaning (`with`/`without` add or drop, `as` sets the encoding, a plain verb sets one setting, an action verb ends the chain), deferring to the language's own constructor idiom, and names a refused value `Invalid{Thing}` with the language's error suffix. | [code.md, Constructors and builders](../../skills/development/naming-software-terms/references/code.md#constructors-and-builders), [code.md, Errors and exceptions](../../skills/development/naming-software-terms/references/code.md#errors-and-exceptions) | Not yet measured |
| R17 | naming-software-terms keeps a concern's settings, errors, commands and test fakes in that concern's module, with only application-wide pieces at the top. | [code.md, Modules and files](../../skills/development/naming-software-terms/references/code.md#modules-and-files) | Not yet measured |

## Protected requirements

naming-software-terms protects four requirements: an accessibility rule, a guard against breaking
consumers, a compliance rule on regulated wording, and the trap the skill teaches in confirmation
copy.

- **R9, accessible names.** product-ui.md gives the rule: every interactive element needs an
  accessible name that contains its visible label and still distinguishes the control.
- **R4, renames that keep consumers working.** The product defaults give the reason: a wrong name
  misleads, while an unsafe rename breaks consumers.
- **R10, regulated wording reproduced exactly.** Respect established constraints gives the reason:
  legal disclosures, consent language and required notices are written by counsel.
- **R8, no invented consequences in a confirmation.** product-ui.md gives the reason: missing facts
  that could change consent block exact confirmation copy, and a shorter modal must not hide an
  unresolved material consequence.

## Benchmark history

naming-software-terms' results are listed in
[Benchmark history](../reports/benchmarks.md#naming-software-terms); the newest, 2026-12-21.json from
2026-12-21, compared a version with 42% fewer words with the current text and with no skill, on
claude-sonnet-5-6. As means over three cases, without, current and short scored 0.843, 0.887 and
0.879 in round 1 and 0.881, 0.863 and 0.838 in round 2, all within the spread between runs, so the current text stays.[^short] The run before it,
2026-11-28.json, compared v1.8.4 with the working tree that adds the pronoun rule for labels and found no
difference on Claude: both versions wrote 0 of 2 pronoun column headers on an integrations table,
because v1.8.4 already named columns by their value.[^result-b]

## Known gaps

naming-software-terms did not beat no skill by more than the spread between runs in either round of
2026-12-21.json, so its cases do not show that it helps claude-sonnet-5-6.[^short] naming-software-terms' R7 rests on no case file: the run comparing the pronoun rule for labels with
v1.8.4, 2026-11-28.json, used a one-off integrations-table brief counted by hand, and the older arm
already named every column by its value.[^result-b] The first benchmark, 2026-10-23.json, measured
quality on Claude only and found the skilled arm worse on q02-medium, 0.86 against 0.93: one skilled
run did not read `schema.sql` first, against R2, and one left `client_name` in the template, failing
q02-medium result.4, against R3, at about 2.2 times the tokens.[^result-a] In the 2026-10-23.json
run, one skilled q03-complex attempt still asserted in the copy facts the code does not establish,
against R8.[^result-a] Codex was run for routing only,
and Grok not at all.[^result-a] R12 has no case, and neither do R14 to R17, added from a review of Laravel naming on 2026-12-10. R9 and R10 have no case either; the forward tests record qualitative
accessibility-label and regulated-wording trials from 16 August 2026, which are not a controlled
benchmark.[^forward] The forward tests hold no trial of how a calendar date or an instant is
shown.[^forward]

[^description]: [SKILL.md, description](../../skills/development/naming-software-terms/SKILL.md)
    loads the skill for choosing, reviewing or standardizing names and terminology and for interface
    text, and declines general prose editing, brand naming and marketing copy.
[^opening]: [SKILL.md, opening](../../skills/development/naming-software-terms/SKILL.md#name-software-terms)
    keeps one vocabulary per concept across code, data contracts and product interfaces while
    preserving intentional layer forms and compatibility mappings.
[^canonical]: [SKILL.md, Keep one canonical term](../../skills/development/naming-software-terms/SKILL.md#keep-one-canonical-term)
    defines parity as shared meaning rather than spelling, and names the translation tax four
    vocabularies for one idea impose.
[^lookup]: [SKILL.md, Look up terms before inventing them](../../skills/development/naming-software-terms/SKILL.md#look-up-terms-before-inventing-them)
    has agents search the codebase's existing term before proposing one.
[^references]: [SKILL.md, Read the relevant reference](../../skills/development/naming-software-terms/SKILL.md#read-the-relevant-reference)
    lists the code, data-and-contracts and product-interface references, and leaves modeling,
    framework schema conventions and HTTP resource and payload design to that work's own guidance.
[^constraints]: [SKILL.md, Respect established constraints](../../skills/development/naming-software-terms/SKILL.md#respect-established-constraints)
    puts marketing and landing pages out of scope and keeps that voice out of the product.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads whenever an
    agent writes text a person will read, interface text included, alongside the skill that owns the
    form.
[^ads]: [writing-advertising-copy's SKILL.md](../../skills/writing/writing-advertising-copy/SKILL.md)
    loads for paid advertising copy such as search-ad headlines and paid social copy.
[^landing]: [designing-landing-pages' SKILL.md](../../skills/design/designing-landing-pages/SKILL.md)
    loads for campaign landing pages.
[^databases]: [designing-databases' SKILL.md](../../skills/design/designing-databases/SKILL.md) loads
    for shaping or reviewing a relational data model before or across engine choice.
[^apis]: [designing-apis' SKILL.md](../../skills/design/designing-apis/SKILL.md) loads for designing
    an HTTP API, its resources and its request and response payloads.
[^uiux]: [designing-ui-ux's SKILL.md](../../skills/design/designing-ui-ux/SKILL.md) loads for
    designing, implementing or critiquing web UI, and its
    [Make actions obvious and predictable](../../skills/design/designing-ui-ux/SKILL.md#make-actions-obvious-and-predictable)
    decides what a control is called while designing it.
[^reviewer]: [writing-quality-reviewer.md](../../subagents/writing-quality-reviewer.md) loads for an
    independent review of text people read, interface titles, labels, buttons, errors and empty
    states included.
[^forward]: [forward-tests.md](../../bench/naming-software-terms/forward-tests.md) records CLI trials
    on 16 August 2026 covering accessibility labels and regulated wording, and calls them qualitative
    forward tests, not a controlled benchmark.
[^result-a]: [2026-10-23.json](../../bench/results/naming-software-terms/2026-10-23.json) records,
    under `agents.claude.quality`, q02-medium at 0.86 with the skill against 0.93 without; under
    `notes`, one skilled run not reading `schema.sql` first, one leaving `client_name` in the
    template, skilled runs using about 2.2 times the tokens, and one skilled q03-complex run asking
    but still asserting the deletion facts; under `agents.codex`, routing only; and under
    `agents.grok`, not run.
[^result-b]: [2026-11-28.json](../../bench/results/naming-software-terms/2026-11-28.json) records, under
    `agents.claude.pronoun_column_headers`, 0 of 2 in both arms, under `cases_run` the integrations
    table brief, under `method` a hand count, and under `notes` no difference because v1.8.4 already
    named columns by their value.
[^short]: [2026-12-21.json](../../bench/results/naming-software-terms/2026-12-21.json) records, under `notes`, the three
    arms' means and the spread in both rounds, and, under `verdict`, why the short version was not
    adopted.
