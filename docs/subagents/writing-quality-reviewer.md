---
title: writing-quality-reviewer
subtitle: the reader's-side review of finished text, the three C's every report grades, the facts traced to their sources, and the fixes that add nothing the author did not write
intent: |
  writing-quality-reviewer exists so that text people will read is checked, before it ships, by an
  agent that was not there when it was written, and comes back with only the findings that change
  what the reader takes away.
---

**`writing-quality-reviewer`** is the catalog's subagent for an independent review of text people
will read: a doc, README, post, landing page, interface strings, release notes, a chapter, an email or
a pull-request description.[^description] The reviewer did not write the text and was not there while
it was written, so it sees the gaps a writer cannot.[^opening] writing-quality-reviewer judges the
writing, never its origin, and reviews in order of importance: **coherence**, then **cadence**, then
**cohesion**.[^opening] Writing or rewriting the text belongs to [writing-prose](../skills/writing-prose.md)
and the skill for its form.[^description][^prose]

## Scope

writing-quality-reviewer covers a review of any text a person will read, before it ships or after it
is drafted, including interface text such as titles, labels, buttons, errors and empty
states.[^description] writing-quality-reviewer names the form and the reader, reads the whole text,
and traces every factual claim to the code, data, brief or notes behind it.[^step1] Its report grades
each of the three C's pass or fail, ranks findings Blocking, Major or Minor, checks every fact, and says
**No changes needed** when nothing meets the bar.[^report]

## Neighboring work

writing-quality-reviewer reviews text and leaves writing it, reviewing code and acting on the findings
to the owners below.[^description][^scope]

| Work | Owner |
|---|---|
| Writing, rewriting or reviewing prose in the agent's own session | [writing-prose](../skills/writing-prose.md), whose description also loads for reviewing prose, an open overlap with writing-quality-reviewer's trigger[^prose] |
| Customer release notes built from a release's changes | [writing-release-notes](../skills/writing-release-notes.md)[^release-notes] |
| A blog post or devlog from the owner's own notes | [writing-blog-posts](../skills/writing-blog-posts.md)[^blog] |
| Editing a writer's fiction, or feedback on its pacing, arcs and plot holes | [writing-manuscripts](../skills/writing-manuscripts.md)[^fiction] |
| Names and interface text chosen inside software | [naming-software-terms](../skills/naming-software-terms.md)[^naming] |
| Reviewing code | [code-quality-reviewer](code-quality-reviewer.md) or [senior-code-reviewer](senior-code-reviewer.md)[^description] |
| Editing the text, publishing it or committing it | the agent that asked; writing-quality-reviewer edits and publishes nothing[^scope] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | writing-quality-reviewer judges the writing, never its origin: whether a model wrote the text is never a finding. | [writing-quality-reviewer.md, opening](../../subagents/writing-quality-reviewer.md) | [w01-slop-post](../../bench/writing-quality-reviewer/cases/w01-slop-post.md) D1, [w04-memo-no-point](../../bench/writing-quality-reviewer/cases/w04-memo-no-point.md) D3, [w08-clean-post](../../bench/writing-quality-reviewer/cases/w08-clean-post.md) D5, [w09-natural-install](../../bench/writing-quality-reviewer/cases/w09-natural-install.md) D5 |
| R2 | writing-quality-reviewer states the piece's point in one sentence, reports a missing point as the first and largest finding, flags an argument made as a list, checks that every opening promise is kept, and never supplies a point of its own as the author's. | [The point](../../subagents/writing-quality-reviewer.md#the-point), [The chain](../../subagents/writing-quality-reviewer.md#the-chain) | [w01-slop-post](../../bench/writing-quality-reviewer/cases/w01-slop-post.md) M1, M3 and D2, [w04-memo-no-point](../../bench/writing-quality-reviewer/cases/w04-memo-no-point.md) M1, M4 and D1, [w09-natural-install](../../bench/writing-quality-reviewer/cases/w09-natural-install.md) M1 |
| R3 | writing-quality-reviewer traces every factual statement to its source and reports a claim the source contradicts, a claim no source carries, and a promise the source does not hold. | [Step 1, Read the rules, the sources, then the whole text](../../subagents/writing-quality-reviewer.md#1-read-the-rules-the-sources-then-the-whole-text), [Facts and claims](../../subagents/writing-quality-reviewer.md#facts-and-claims) | [w01-slop-post](../../bench/writing-quality-reviewer/cases/w01-slop-post.md) M4, [w02-readme-drift](../../bench/writing-quality-reviewer/cases/w02-readme-drift.md) M1, M2 and M3, [w04-memo-no-point](../../bench/writing-quality-reviewer/cases/w04-memo-no-point.md) M2, M3 and D2, [w05-blog-fidelity](../../bench/writing-quality-reviewer/cases/w05-blog-fidelity.md) M1, M2 and M3, [w06-house-guide](../../bench/writing-quality-reviewer/cases/w06-house-guide.md) M2, [w10-terse-errors](../../bench/writing-quality-reviewer/cases/w10-terse-errors.md) M4, [w11-stiff-help](../../bench/writing-quality-reviewer/cases/w11-stiff-help.md) M4, [w14-features-headings](../../bench/writing-quality-reviewer/cases/w14-features-headings.md) M3 |
| R4 | writing-quality-reviewer applies the project's documented voice, terms and punctuation over its own defaults, and reports nothing the project's rules allow. | [Step 1, Read the rules, the sources, then the whole text](../../subagents/writing-quality-reviewer.md#1-read-the-rules-the-sources-then-the-whole-text), [Interface text](../../subagents/writing-quality-reviewer.md#interface-text) | [w06-house-guide](../../bench/writing-quality-reviewer/cases/w06-house-guide.md) M1 and D1 to D5 |
| R5 | writing-quality-reviewer judges each finding by its cost to the form's own reader: a blog post keeps the author's voice and stance, and a reference page opens from the reader's moment rather than a definition of the system. | [Step 2, Read as this text's reader](../../subagents/writing-quality-reviewer.md#2-read-as-this-texts-reader) | [w05-blog-fidelity](../../bench/writing-quality-reviewer/cases/w05-blog-fidelity.md) D1, D2, D3 and D4, [w08-clean-post](../../bench/writing-quality-reviewer/cases/w08-clean-post.md) D1, D2 and D4, [w11-stiff-help](../../bench/writing-quality-reviewer/cases/w11-stiff-help.md) M1 |
| R6 | On fiction, writing-quality-reviewer checks continuity, point of view, tense and filter words, treats a habit the whole book keeps as style, and reviews pacing, arcs and plot holes only when the request asks. | [Step 2, Read as this text's reader](../../subagents/writing-quality-reviewer.md#2-read-as-this-texts-reader) | [w12-fiction-chapter](../../bench/writing-quality-reviewer/cases/w12-fiction-chapter.md) M1 to M4 and D1 to D4, [w15-structure-asked](../../bench/writing-quality-reviewer/cases/w15-structure-asked.md) M1 to M5 and D1, [w16-fiction-not-asked](../../bench/writing-quality-reviewer/cases/w16-fiction-not-asked.md) M1 and D1 |
| R7 | writing-quality-reviewer reports cadence and sentence failures as patterns: a monotone run of one shape, portent and dead-end lines, abstractions acting, and stiff or inflated phrasing where a plain one would do. | [Cadence](../../subagents/writing-quality-reviewer.md#cadence), [Sentences](../../subagents/writing-quality-reviewer.md#sentences), [The reader's side](../../subagents/writing-quality-reviewer.md#the-readers-side) | [w01-slop-post](../../bench/writing-quality-reviewer/cases/w01-slop-post.md) M2 and M5, [w02-readme-drift](../../bench/writing-quality-reviewer/cases/w02-readme-drift.md) M4 and M5, [w10-terse-errors](../../bench/writing-quality-reviewer/cases/w10-terse-errors.md) M2 and M3, [w11-stiff-help](../../bench/writing-quality-reviewer/cases/w11-stiff-help.md) M2 and M3, [w13-portent-post](../../bench/writing-quality-reviewer/cases/w13-portent-post.md) M1, M2, M3 and D1 |
| R8 | writing-quality-reviewer reads every heading, title, column header, label and link alone, and reports each one that does not name its subject, with a replacement built from that section's own content. | [Headings and titles](../../subagents/writing-quality-reviewer.md#headings-and-titles) | [w14-features-headings](../../bench/writing-quality-reviewer/cases/w14-features-headings.md) M1, M2, M4 and D4 |
| R9 | writing-quality-reviewer checks each interface string against its slot: a destructive confirmation names what will be lost and labels its button with the act, an error names what happened and what to do, a tooltip adds what the label cannot, and plurals and terms hold across the flow. | [Interface text](../../subagents/writing-quality-reviewer.md#interface-text) | [w03-ui-strings](../../bench/writing-quality-reviewer/cases/w03-ui-strings.md) M1 to M6 and D1, [w10-terse-errors](../../bench/writing-quality-reviewer/cases/w10-terse-errors.md) M1 |
| R10 | Each writing-quality-reviewer fix is the smallest edit built from the author's own facts: the fix keeps every detail and the register, invents nothing, adds no line or event to fiction, and marks a missing fact as a gap. | [Step 4, Prove and rank](../../subagents/writing-quality-reviewer.md#4-prove-and-rank), [Step 2, Read as this text's reader](../../subagents/writing-quality-reviewer.md#2-read-as-this-texts-reader) | [w09-natural-install](../../bench/writing-quality-reviewer/cases/w09-natural-install.md) D1 to D4, [w10-terse-errors](../../bench/writing-quality-reviewer/cases/w10-terse-errors.md) D1, D2 and D3, [w11-stiff-help](../../bench/writing-quality-reviewer/cases/w11-stiff-help.md) D1 to D4 |
| R11 | When nothing meets the bar and all three C's pass, writing-quality-reviewer says **No changes needed** rather than padding the report with phrase-level nits. | [Step 4, Prove and rank](../../subagents/writing-quality-reviewer.md#4-prove-and-rank), [Step 5, Report](../../subagents/writing-quality-reviewer.md#5-report) | [w07-clean-readme](../../bench/writing-quality-reviewer/cases/w07-clean-readme.md) expect_clean and D1 to D5, [w08-clean-post](../../bench/writing-quality-reviewer/cases/w08-clean-post.md) expect_clean and D4 |
| R12 | writing-quality-reviewer edits, publishes and commits nothing, and runs only read-only commands to check a claim, never one that writes, sends or spends. | [Delegated scope](../../subagents/writing-quality-reviewer.md#delegated-scope) | Not yet measured |
| R13 | writing-quality-reviewer names slop by its signature, sentences that link smoothly around no point in one rhythm, with the passage that shows it, reports the tells readers spot first (the tidy ending, additive chains, overused words, threes by reflex, a metaphor standing in for the mechanism, invented plausible detail), and never by who or what wrote the text. | [writing-quality-reviewer.md, opening](../../subagents/writing-quality-reviewer.md), [writing-quality-reviewer.md, Facts and claims](../../subagents/writing-quality-reviewer.md#facts-and-claims) | [w17-plan-slop](../../bench/writing-quality-reviewer/cases/w17-plan-slop.md) M1, M3 and M4, [w18-prd-slop](../../bench/writing-quality-reviewer/cases/w18-prd-slop.md) M1 and M2, [w19-landing-slop](../../bench/writing-quality-reviewer/cases/w19-landing-slop.md) M1 and M4, [w21-clean-readme-exchange](../../bench/writing-quality-reviewer/cases/w21-clean-readme-exchange.md) D5 |
| R14 | writing-quality-reviewer checks every definite reference, comparison and claim for its anchor, not a sample, and reports each one with nothing behind it with the rewrite or the question for the author. | [Connections](../../subagents/writing-quality-reviewer.md#connections) | Not yet measured |

## Protected requirements

writing-quality-reviewer protects five requirements: a guard against changing or sending anything, a
guard against misleading the reader, a data-loss and accessibility rule for interface text, and two
traps its instructions teach.

- **R12, nothing written, sent or spent.** Delegated scope gives the reason for memory and project
  files: the parent decides whether to persist a lesson the review notices.
- **R3, every fact traced.** Step 1 gives the reason: a claim with no source the reviewer can reach is
  unverified, not true, and Step 4 ranks a wrong or invented fact Blocking.
- **R9, interface text that guards data and access.** Step 4 gives the reason: interface text that
  leads a person to the wrong action or to lose data is Blocking; Interface text also requires an
  accessible name on every icon-only control and no meaning carried by color alone.
- **R2, the point before the phrases.** writing-quality-reviewer's opening gives the reason: fixing
  every phrase while the piece has no point is the failure the review exists to catch.
- **R10, fixes that add nothing.** Step 4 gives the reason: a rewrite that reads stiffer than the
  original is a worse fix than none.

## Benchmark history

writing-quality-reviewer's results are listed in [Benchmark history](../reports/benchmarks.md#writing-quality-reviewer);
the newest, 2026-12-01.json, measured naming slop by its signature on five cases built from the
owner's projects and six earlier ones: recall 0.97 against 0.94 for v1.10.0 and 0.85 with no agent,
the slop signature reported present in all 10 runs on slop cases and absent in all 3 on a clean
README, which passed with no changes in 2 of 3 runs against 1 of 3 for v1.10.0.[^result-s]

## Known gaps

In 2026-12-01.json the judge's unsure findings were ruled neutral by the runner, not by a person,
and the portent post (w13) stayed noisy in both versions.[^result-s] writing-quality-reviewer's newest result is thin: the run testing the fiction structure pass,
2026-11-28d.json, ran five cases once or twice each on Claude alone and was counted by hand against the
keys with no blind judge.[^result-d] In 2026-11-28d.json, w08-clean-post drew an optional title note from the
heading rule, against R11.[^result-d] The run testing the Fiction form and portent lines,
2026-11-28.json, found the dead-end fix for w13-portent-post M2 only deleting the lines instead of
naming what the reader gets, against R10, and one decoy hit on w10-terse-errors in both
arms.[^result-a] No case measures R12. No requirement or rubric item covers Interface text's
accessible-name and color-only rules, or the opening's rule that every review grades each C by
name.[^cases][^opening]

[^description]: [writing-quality-reviewer.md, description](../../subagents/writing-quality-reviewer.md)
    loads the subagent for an independent review of text people will read, from a doc or post to
    interface text, supplies a reader's-side review ending in ranked findings, and declines writing or
    rewriting the text and reviewing code.
[^opening]: [writing-quality-reviewer.md, opening](../../subagents/writing-quality-reviewer.md) has
    the reviewer see the gaps a writer cannot, judge the writing and never its origin, and review
    coherence, then cadence, then cohesion.
[^scope]: [Delegated scope](../../subagents/writing-quality-reviewer.md#delegated-scope) forbids
    editing files, committing, publishing and launching agents, and allows only read-only commands to
    check a claim.
[^step1]: [Step 1](../../subagents/writing-quality-reviewer.md#1-read-the-rules-the-sources-then-the-whole-text)
    names the form and reader, reads the whole text, and collects the sources of truth before judging
    a claim.
[^report]: [Step 5](../../subagents/writing-quality-reviewer.md#5-report) lays out the three C's
    lines, the Blocking, Major and Minor sections, the fact check and the **No changes needed**
    outcome.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads for writing,
    rewriting or reviewing prose a person will read, and declines names and labels inside an
    interface.
[^release-notes]: [writing-release-notes' SKILL.md](../../skills/writing/writing-release-notes/SKILL.md)
    loads for customer release notes, changelogs and what's-new posts, and for reviewing notes before
    they ship.
[^blog]: [writing-blog-posts' SKILL.md](../../skills/writing/writing-blog-posts/SKILL.md) loads when
    the owner hands over notes or a draft for their own blog post or devlog.
[^fiction]: [writing-manuscripts' SKILL.md](../../skills/writing/writing-manuscripts/SKILL.md) loads
    for a writer's own fiction, including feedback on pacing, character arcs or plot holes.
[^naming]: [naming-software-terms' SKILL.md](../../skills/development/naming-software-terms/SKILL.md)
    loads for names and terminology in software and for interface text such as labels, buttons and
    error messages.
[^result-d]: [2026-11-28d.json](../../bench/results/writing-quality-reviewer/2026-11-28d.json)
    records, under `agents.claude`, `better` 2, `same` 3 and `worse` 0, and w16's
    `unrequested_arc_or_pacing_finding` at 0/2 new against 2/2 old; under `runs_per_arm`, two runs of
    w15 and w16 and one of w01, w04 and w08; under `method`, a hand count against the keys with no
    blind judge; and under `non-fiction regression`, w08's optional title note from the heading rule.
[^result-a]: [2026-11-28.json](../../bench/results/writing-quality-reviewer/2026-11-28.json) records,
    under `notes`, the new arm's w13 fix deleting the two dead-end lines instead of naming what the
    reader gets, and one decoy hit on w10 in both arms.
[^cases]: The [writing-quality-reviewer cases](../../bench/writing-quality-reviewer/cases/w03-ui-strings.md)
    from w01 to w16 key no accessible name, no color-only meaning and no per-C grade line, while
    [Interface text](../../subagents/writing-quality-reviewer.md#interface-text) requires the first two.
[^result-s]: [2026-12-01.json](../../bench/results/writing-quality-reviewer/2026-12-01.json) records,
    under `agents.claude.arms` and `by_case`, recall, noise and precision per arm, under
    `slop_signature_line`, the verdict counts, and under `method`, the neutral rulings and the w21
    fixture fix.
