---
title: Benchmark history
subtitle: every recorded benchmark result for each skill and subagent, newest first, with the arms each run compared and the figures it reported
intent: |
  The benchmark history exists so that a change to a skill or subagent, and the next benchmark of
  one, is judged against what earlier runs measured, figure for figure, rather than against memory
  of them.
---

The **benchmark history** lists every result recorded under `bench/results/`, where each benchmark
run writes one JSON file into the folder of the skill or subagent it measured.[^layout] Each skill's
and subagent's requirements page links its section here, and the history shows which ones have been
measured, against what, and what the newest run found. The method behind a run is in
[benchmark-skill.md](../../prompts/benchmark-skill.md).

Each row is one result file. **Date** is the run's date; a letter after the date in the file name,
as in `2026-11-10b.json`, marks a later run on the same day,[^same-day] unless
its row says the run came earlier and was recorded later. **Compared** names the arms:
"with" and "without" the skill, "old" a released version or commit, "new" the working tree at the
time of the run, and "none" a plain session with no skill or subagent.[^arms] A row naming a first to
fourth wording numbers successive drafts of the new text, and its record lists each draft's hash under
`wordings`.[^wordings] A "with" or "without"
score in a skill's row is a rubric score from 0 to 1, graded against a rubric written before the
first run, unless the row names another measure, such as a count made by hand.[^quality][^by-hand] **Result** copies the figures from the record exactly; a score whose meaning the
record states carries that meaning, and any other score is shown as the record gives it. **Record**
links the JSON file.

## Newest results

The summary lists every skill and subagent in the catalog with its newest result; the date links the
record.

| Name | Date | Agents | Compared | Headline |
|---|---|---|---|---|
| [debugging-code](#debugging-code) | [2026-12-21](../../bench/results/debugging-code/2026-12-21b.json) | Claude | new wording vs current | Score 0.0; asking for common cases in place of boundary cases scored lower in both rounds and was dropped |
| [designing-admin-screens](#designing-admin-screens) | [2026-12-29h](../../bench/results/designing-admin-screens/2026-12-29h.json) | Claude | new vs v2.4.6 | q12-driving-school 11 of 12 new against 7 of 12 old, one run each |
| [designing-apis](#designing-apis) | No result recorded | None | None | No benchmark result recorded |
| [designing-assets](#designing-assets) | No result recorded | None | None | No benchmark result recorded |
| [designing-databases](#designing-databases) | No result recorded | None | None | No benchmark result recorded |
| [designing-landing-pages](#designing-landing-pages) | [2026-11-28](../../bench/results/designing-landing-pages/2026-11-28.json) | Claude | new vs v1.8.4 | Runs with a label failing alone, 0/2 new against 1/2 old |
| [designing-pdfs](#designing-pdfs) | No result recorded | None | None | No benchmark result recorded |
| [designing-ui-ux](#designing-ui-ux) | No result recorded | None | None | No benchmark result recorded |
| [directing-ai-video](#directing-ai-video) | No result recorded | None | None | No benchmark result recorded |
| [directing-character-images](#directing-character-images) | No result recorded | None | None | No benchmark result recorded |
| [engineering-performance](#engineering-performance) | [2026-12-22](../../bench/results/engineering-performance/2026-12-22.json) | Claude | with vs without | Score 0.0; slightly higher with the skill on all three cases, never by more than the spread; loaded in 5/5 runs on both cases that should load it |
| [game-2d-art](#game-2d-art) | No result recorded | None | None | No benchmark result recorded |
| [game-2d-rendering](#game-2d-rendering) | No result recorded | None | None | No benchmark result recorded |
| [game-3d-models](#game-3d-models) | No result recorded | None | None | No benchmark result recorded |
| [game-agent-behavior](#game-agent-behavior) | No result recorded | None | None | No benchmark result recorded |
| [game-animation](#game-animation) | No result recorded | None | None | No benchmark result recorded |
| [game-cameras-and-controls](#game-cameras-and-controls) | No result recorded | None | None | No benchmark result recorded |
| [game-design](#game-design) | No result recorded | None | None | No benchmark result recorded |
| [game-isometric-worlds](#game-isometric-worlds) | No result recorded | None | None | No benchmark result recorded |
| [game-levels](#game-levels) | No result recorded | None | None | No benchmark result recorded |
| [game-management-sims](#game-management-sims) | No result recorded | None | None | No benchmark result recorded |
| [game-pathfinding](#game-pathfinding) | No result recorded | None | None | No benchmark result recorded |
| [game-player-experience](#game-player-experience) | No result recorded | None | None | No benchmark result recorded |
| [game-runtimes](#game-runtimes) | No result recorded | None | None | No benchmark result recorded |
| [game-tile-worlds](#game-tile-worlds) | No result recorded | None | None | No benchmark result recorded |
| [game-traffic](#game-traffic) | No result recorded | None | None | No benchmark result recorded |
| [game-unreal-ui](#game-unreal-ui) | No result recorded | None | None | No benchmark result recorded |
| [game-unreal-worlds](#game-unreal-worlds) | No result recorded | None | None | No benchmark result recorded |
| [game-world-generation](#game-world-generation) | No result recorded | None | None | No benchmark result recorded |
| [game-world-simulations](#game-world-simulations) | No result recorded | None | None | No benchmark result recorded |
| [managing-development-work](#managing-development-work) | [2026-12-22](../../bench/results/managing-development-work/2026-12-22.json) | Claude | short vs current vs without | Score 0.0; a version with 20% fewer words scored 0.859 against 0.855, inside the spread, and was not adopted; 0.806 without the skill |
| [managing-github](#managing-github) | [2026-12-22](../../bench/results/managing-github/2026-12-22.json) | Claude | with vs without | Score 0.67; better on filing an issue and opening a pull request, the same on merging; loaded in 5/5 runs on both cases that should load it |
| [marketing-ecommerce](#marketing-ecommerce) | No result recorded | None | None | No benchmark result recorded |
| [marketing-lead-compliance](#marketing-lead-compliance) | No result recorded | None | None | No benchmark result recorded |
| [marketing-search-visibility](#marketing-search-visibility) | No result recorded | None | None | No benchmark result recorded |
| [naming-software-terms](#naming-software-terms) | [2026-12-21](../../bench/results/naming-software-terms/2026-12-21.json) | Claude | short vs current vs without | Score 0.0; a version with 42% fewer words had equal quality, and neither version beat no skill by more than the spread |
| [researching-competitors](#researching-competitors) | No result recorded | None | None | No benchmark result recorded |
| [researching-customers](#researching-customers) | No result recorded | None | None | No benchmark result recorded |
| [researching-markets](#researching-markets) | No result recorded | None | None | No benchmark result recorded |
| [researching-topics](#researching-topics) | [2026-09-19](../../bench/results/researching-topics/2026-09-19.json) | Claude | with vs without | Score 0.4; quality 1.0 with on every difficulty against 0.6, 0.57 and 0.62 without; routing 4 of 6 |
| [reviewing-code](#reviewing-code) | [2026-12-22](../../bench/results/reviewing-code/2026-12-22b.json) | Claude | bug-bar wording vs v2.3.6 vs without | Score 0.5; on six new cases in two rounds, the bug-bar wording refused no sound change where v2.3.6 refused two of three in every run, and both reported every real bug; it then did worse on real past changes, so main has v2.3.6's text again |
| [testing-code](#testing-code) | [2026-12-22](../../bench/results/testing-code/2026-12-22.json) | Claude | common-cases wording vs v2.3.6 vs without | Score 0.0; no difference shown on three cases, 0.921 against 0.938, and 0.933 without the skill, so main has v2.3.6's text again |
| [using-axmol](#using-axmol) | No result recorded | None | None | No benchmark result recorded |
| [using-blender](#using-blender) | No result recorded | None | None | No benchmark result recorded |
| [using-cpp](#using-cpp) | No result recorded | None | None | No benchmark result recorded |
| [using-csharp](#using-csharp) | [2026-10-27](../../bench/results/using-csharp/2026-10-27.json) | Claude | skill against two AGENTS.md arms without it | Score 0.0; every arm scored 9 or 10 of 10 on q04-revisions |
| [using-django](#using-django) | [2026-11-13](../../bench/results/using-django/2026-11-13.json) | Claude | with vs without | Score 0.67; q03-complex 1.0 with against 0.69 without; routing 3/6 |
| [using-electron](#using-electron) | [2026-10-24](../../bench/results/using-electron/2026-10-24.json) | Claude | with vs without | Score 1.0; better on all three quality cases |
| [using-gdscript](#using-gdscript) | No result recorded | None | None | No benchmark result recorded |
| [using-godot](#using-godot) | No result recorded | None | None | No benchmark result recorded |
| [using-inertia](#using-inertia) | No result recorded | None | None | No benchmark result recorded |
| [using-javascript](#using-javascript) | [2026-11-29](../../bench/results/using-javascript/2026-11-29.json) | Claude, Codex | with vs without | Score 0.5; better on 0 of 3 cases on Claude and 3 of 3 by small margins on Codex |
| [using-laravel](#using-laravel) | [2026-12-01](../../bench/results/using-laravel/2026-12-01.json) | Claude | new vs v1.10.0 vs none | q02-cart-relation 0.889 new against 0.444 old and 0.278 none |
| [using-mongodb](#using-mongodb) | No result recorded | None | None | No benchmark result recorded |
| [using-mysql](#using-mysql) | No result recorded | None | None | No benchmark result recorded |
| [using-php](#using-php) | [2026-10-24](../../bench/results/using-php/2026-10-24.json) | Claude | with vs without | Score 0.33; better on q03-complex only |
| [using-postgres](#using-postgres) | No result recorded | None | None | No benchmark result recorded |
| [using-python](#using-python) | No result recorded | None | None | No benchmark result recorded |
| [using-reactjs](#using-reactjs) | [2026-10-24](../../bench/results/using-reactjs/2026-10-24.json) | Claude | with vs without | Score 0.33; q03-complex 0.965 with against 0.36 without |
| [using-redis](#using-redis) | No result recorded | None | None | No benchmark result recorded |
| [using-rust](#using-rust) | [2026-10-24](../../bench/results/using-rust/2026-10-24.json) | Claude | with vs without | Score 0.25; better on q01-easy only |
| [using-sqlite](#using-sqlite) | No result recorded | None | None | No benchmark result recorded |
| [using-tailwindcss](#using-tailwindcss) | No result recorded | None | None | No benchmark result recorded |
| [using-tauri](#using-tauri) | [2026-10-24](../../bench/results/using-tauri/2026-10-24.json) | Claude | with vs without | Score 0.33; q02-medium 0.964 with against 0.786 without |
| [using-ubuntu-server](#using-ubuntu-server) | No result recorded | None | None | No benchmark result recorded |
| [using-unreal-engine](#using-unreal-engine) | No result recorded | None | None | No benchmark result recorded |
| [using-vuejs](#using-vuejs) | No result recorded | None | None | No benchmark result recorded |
| [writing-advertising-copy](#writing-advertising-copy) | No result recorded | None | None | No benchmark result recorded |
| [writing-agent-instructions](#writing-agent-instructions) | [2026-12-15](../../bench/results/writing-agent-instructions/2026-12-15.json) | Claude | line 3 naming limits and wider access vs the line before | A reviewer's refusal built 0/6 new, 3/6 old, 3/3 no rules; guards and gates 15/15 |
| [writing-blog-posts](#writing-blog-posts) | [2026-11-28](../../bench/results/writing-blog-posts/2026-11-28.json) | Claude | with vs without | Words kept in order 1.0 and 1.0 with against 0.919 and 0.925 without |
| [writing-bug-tickets](#writing-bug-tickets) | [2026-10-22](../../bench/results/writing-bug-tickets/2026-10-22.json) | Claude, Codex | with vs without | Score 0.92; better in 12 of 12 on Claude and 10 of 12 on Codex |
| [writing-docs](#writing-docs) | [2026-12-01b](../../bench/results/writing-docs/2026-12-01b.json) | Claude | new vs v1.10.0, none on q06 | q06-explain-reminders 0.945 new against 0.861 old and 0.722 none |
| [writing-implementation-plans](#writing-implementation-plans) | [2026-10-22](../../bench/results/writing-implementation-plans/2026-10-22.json) | Claude, Codex (routing only) | with vs without | Score 1.0; q01-plan 1.0 with against 0.67 without on Claude |
| [writing-stories](#writing-stories) | [2026-12-05b](../../bench/results/writing-stories/2026-12-05b.json) | Claude | with vs without, three cases | Score 0.67; q06-tenser-half 1.0 and 0.875 with against 0.625 without, q11-no-portent 0.9 and 0.9 against 0.5, q03-line-edit 0.9 and 0.9 against 1.0 |
| [writing-prose](#writing-prose) | [2026-12-01f](../../bench/results/writing-prose/2026-12-01f.json) | Claude | new vs v1.10.0 vs none on every case, routing on three descriptions | Sounding like a person 0.88 new, 0.70 old, 0.66 none; routing 14/27 should-load runs against 4/27 for v1.10.0 |
| [writing-release-notes](#writing-release-notes) | [2026-12-05b](../../bench/results/writing-release-notes/2026-12-05b.json) | Claude | with vs without, two cases | Score 0.5; q05-short-budget 0.857 and 0.857 with against 0.714 without, q01-full tied |
| [writing-skills](#writing-skills) | [2026-12-05b](../../bench/results/writing-skills/2026-12-05b.json) | Claude | with vs without, writer stage of three cases | Score 0.33; q04-offer-script 0.417 and 0.417 with against 0.167 without, q03-tighten 0.833 and 0.75 against 0.833, q01-clubroll 0.955 and 0.955 against 1.0 |
| [writing-social-content](#writing-social-content) | No result recorded | None | None | No benchmark result recorded |
| [writing-task-tickets](#writing-task-tickets) | [2026-12-02f](../../bench/results/writing-task-tickets/2026-12-02f.json) | Claude | skilled arm on four cases | Better than the control on all four; the full set, 2026-12-02e.json, routing 3 of 4 |
| [admin-screen-reviewer](#admin-screen-reviewer) | [2026-12-29e](../../bench/results/admin-screen-reviewer/2026-12-29e.json) | Claude | the subagent only | 11 of 11 planted faults that show only in motion or in use, one run |
| [change-analyst](#change-analyst) | [2026-11-29](../../bench/results/change-analyst/2026-11-29b.json) | Claude | the merge-base rule, read by hand | c02-branch compared from the merge base in 2 of 2 runs; the full comparison, 2026-11-29.json, scored c01-release 0.917 against 0.771 and c02-branch 1.0 against 0.667 |
| [code-quality-reviewer](#code-quality-reviewer) | [2026-12-21](../../bench/results/code-quality-reviewer/2026-12-21c.json) | Claude | narrower workflow wording vs old (in use) vs none, six held-out cases | Score 0.0; serious items found 51/51 in both arms and 50/51 none, noise per run 0 in both and 0.39 none |
| [dry-simplicity-reviewer](#dry-simplicity-reviewer) | [2026-12-21](../../bench/results/dry-simplicity-reviewer/2026-12-21.json) | Claude | short and workflow wordings vs old (in use) vs none | Score -0.02; recall 0.929 old, 0.958 short, 0.959 workflow and 0.886 none; noise per run 0.36, 0.24, 0.38 and 0.52 |
| [senior-code-reviewer](#senior-code-reviewer) | [2026-12-21](../../bench/results/senior-code-reviewer/2026-12-21b.json) | Claude | simpler, checklist and checklist workflow wordings vs old (in use) vs none | Score 0.017; serious items found 53/57 old, 50, 48 and 49 for the new wordings, 51 none; sound changes refused 2/15 old, 0/15 the rest |
| [test-coverage-auditor](#test-coverage-auditor) | [2026-12-21](../../bench/results/test-coverage-auditor/2026-12-21b.json) | Claude | first, short and workflow wordings vs old (in use) vs none, five cases | Score 0.13; serious items found 50/51 old, 48, 51 and 49 for the new wordings, 50 none; noise per run 0.6, 0.33, 0.47, 0.6 and 1 |
| [writing-quality-reviewer](#writing-quality-reviewer) | [2026-12-01](../../bench/results/writing-quality-reviewer/2026-12-01.json) | Claude | new vs v1.10.0 vs none | Recall 0.97 new, 0.94 old, 0.85 none; slop signature present 10/10 on slop, absent 3/3 on a clean README |

## Skills

### debugging-code

debugging-code's requirements are on [debugging-code](../skills/debugging-code.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-21 (second run) | a new wording of the line on checking a fix, common cases in place of boundary cases, vs the current text (skill hash `738393f37655c2a8`), on q01-easy, q02-medium and q03-complex | Claude Code 2.1.354, claude-sonnet-5-6, 3 runs per arm in each of two rounds, then 14 more runs on q03-complex; blind claude-opus-5-6 judge; Codex and Grok not run | Score 0.0; the new wording was dropped. New, current: round 1 0.895, 0.912; round 2 0.885, 0.923; q03-complex over the runs that loaded the skill 0.812, 0.863 | [2026-12-21b.json](../../bench/results/debugging-code/2026-12-21b.json) |
| 2026-12-21 | loading only, skill hash `738393f37655c2a8`, on the four routing cases and the three quality prompts, with the seven development skills deployed; then a clause added to the description against the current one | Claude Code 2.1.354, claude-sonnet-5-6 and claude-opus-5-6, 5 runs per case per model; Codex and Grok not run | Loaded in 5/5 runs on every case that should load it, on both models, except q03-complex on claude-sonnet-5-6, 3/5; near misses 0/5. In a fresh round on q03-complex with claude-sonnet-5-6, the current description loaded in 5/5 and the one with the added clause in 4/5, so the description stays | [2026-12-21.json](../../bench/results/debugging-code/2026-12-21.json) |
| 2026-11-29 | with vs without the skill (skill hash `295e444c0d6530f0`), first benchmark of the skill with cases, cases version 1, on q01-easy, q02-medium, q03-complex and four routing cases; Codex loaded the runner's own global skills in both arms | Claude Code 2.1.332, claude-sonnet-5-5; Codex 0.172.0, default model; 3 runs per arm; blind claude-opus-5-5 judge; Grok out of credits | Score 0.83. Claude: routing 3/4, better 3, same 0, worse 0, score 1.0; fired 2/3, 3/3 and 0/3; q01-easy 0.883 with, 0.767 without; q02-medium 0.666, 0.606; q03-complex 0.8, 0.767. Codex: routing 4/4, better 2, same 1, worse 0, score 0.67; fired 3/3 on each; q01-easy 0.983, 0.967; q02-medium 0.788, 0.697; q03-complex 0.683, 0.567 | [2026-11-29.json](../../bench/results/debugging-code/2026-11-29.json) |

### designing-admin-screens

designing-admin-screens' requirements are on
[designing-admin-screens](../skills/designing-admin-screens.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-29 (h) | new (settings pages in their own column, a record's sidebar, long panels, skill hash `f55a3bf21ff5dae6`) vs old (v2.4.6) on q12-driving-school | Claude, claude-sonnet-5-6, 1 run per arm, graded by the author by using the pages | 11 of 12 new, 7 of 12 old | [2026-12-29h.json](../../bench/results/designing-admin-screens/2026-12-29h.json) |
| 2026-12-29 (g) | new (reports and charts, filters behind one button, approvals, skill hash `a2419b39344473e2`) vs old (v2.4.4) on q11-linen-service | Claude, claude-sonnet-5-6, 1 run per arm, graded by the author by using the pages | 11 of 12 new, 6 of 12 old | [2026-12-29g.json](../../bench/results/designing-admin-screens/2026-12-29g.json) |
| 2026-12-29 (f) | new (shorter main page, stacked notes, keyboard in lists, skill hash `2e67578c75950a5d`) vs old (v2.4.3) on q10-repair-shop | Claude, claude-sonnet-5-6, 1 run per arm, graded by the author by using the pages | 11 of 12 new, 9 of 12 old | [2026-12-29f.json](../../bench/results/designing-admin-screens/2026-12-29f.json) |
| 2026-12-29 (e) | new (the rule on motion, skill hash `f9e48d75f857164e`) vs old (v2.4.2) on q09-climbing-hall | Claude, claude-sonnet-5-6, 1 run per arm, graded by the author from every frame | 8 of 8 new, 4 of 8 old | [2026-12-29e.json](../../bench/results/designing-admin-screens/2026-12-29e.json) |
| 2026-12-29 (d) | new (actions on many rows, questions, notices and the side panel, on two versions before the released one) vs old (v2.4.1) on q07-library; new alone on q08-nursery | Claude, claude-sonnet-5-6, 1 run per arm, graded by the author by using the pages | q07: 6 of 6 new, 5 of 6 old; q08: 9 of 9 new | [2026-12-29d.json](../../bench/results/designing-admin-screens/2026-12-29d.json) |
| 2026-12-29 (c) | new (skill hash `c67f27f6b904f6bb`: a form's fields in the filler's order, a panel's footer only with a job, field text of 16 on a phone) vs old (v2.4.0), on q06-marina, written for these rules | Claude, claude-sonnet-5-6, 1 run per arm, graded by the author from pictures and measurements | 6 of 6 new, 1 of 6 old | [2026-12-29c.json](../../bench/results/designing-admin-screens/2026-12-29c.json) |
| 2026-12-29 (b) | the skill alone on q03-theater, q04-animal-clinic and q05-book-publisher, corrected after q03 and q04; q05 ran on skill hash `8376f8746e3a7cc1` | Claude, claude-sonnet-5-6, 1 run per case, graded by the author from pictures and measurements | q03: 9 of 10; q04: 10 of 10; q05: 9 of 9 | [2026-12-29b.json](../../bench/results/designing-admin-screens/2026-12-29b.json) |
| 2026-12-29 | the draft skill vs none on q01-music-school, the skill alone on q02-kennel, and routing; the skill was corrected after the runs | Claude, claude-sonnet-5-6 and claude-opus-5-6, 1 run per arm, graded by the author from pictures and measurements | q01: 8.5 of 9 with (Sonnet), 9 with (Opus), 3.5 without (Opus); q02: 7 of 7 with (Sonnet); routing 7 of 8, then 9 of 9 with the committed description | [2026-12-29.json](../../bench/results/designing-admin-screens/2026-12-29.json) |

### designing-apis

designing-apis has no recorded benchmark result; its requirements are on
[designing-apis](../skills/designing-apis.md).

### designing-assets

designing-assets has no recorded benchmark result; its requirements are on
[designing-assets](../skills/designing-assets.md).

### designing-databases

designing-databases has no recorded benchmark result; its requirements are on
[designing-databases](../skills/designing-databases.md).

### designing-landing-pages

designing-landing-pages' requirements are on
[designing-landing-pages](../skills/designing-landing-pages.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-11-28 | new (the working tree, where every headline, section heading, feature label and table column header says what it covers when read alone) vs old (v1.8.4), on one features section with a two-plan table and a brief asking for punchy headings | Claude, claude-opus-5-5, 2 runs per arm, counted by hand | Runs with labels failing alone 0/2 new against 1/2 old ('Who it is for'); better 1, same 0, worse 0 | [2026-11-28.json](../../bench/results/designing-landing-pages/2026-11-28.json) |

### designing-pdfs

designing-pdfs has no recorded benchmark result; its requirements are on
[designing-pdfs](../skills/designing-pdfs.md).

### designing-ui-ux

designing-ui-ux has no recorded benchmark result; its requirements are on
[designing-ui-ux](../skills/designing-ui-ux.md).

### directing-ai-video

directing-ai-video has no recorded benchmark result; its requirements are on
[directing-ai-video](../skills/directing-ai-video.md).

### directing-character-images

directing-character-images has no recorded benchmark result; its requirements are on
[directing-character-images](../skills/directing-character-images.md).

### engineering-performance

engineering-performance's requirements are on
[engineering-performance](../skills/engineering-performance.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-22 | with vs without the skill (skill hash `c2f0e58a35d0a27b`), first benchmark of the skill, cases version 1, on q01-easy, q02-medium, q03-complex and three routing cases | Claude Code 2.1.354, claude-sonnet-5-6, 3 runs per arm; loading on claude-sonnet-5-6 and claude-opus-5-6, 5 runs per case; blind claude-opus-5-6 judge; Codex and Grok not run | Score 0.0: better 0, same 3, worse 0. With, without: q01-easy 0.875, 0.812; q02-medium 0.917, 0.854; q03-complex 0.963, 0.926. r01-direct and r02-indirect loaded in 5/5 runs on both models, r03-near-miss in 0/5 | [2026-12-22.json](../../bench/results/engineering-performance/2026-12-22.json) |

### game-2d-art

game-2d-art has no recorded benchmark result; its requirements are on
[game-2d-art](../skills/game-2d-art.md).

### game-2d-rendering

game-2d-rendering has no recorded benchmark result; its requirements are on
[game-2d-rendering](../skills/game-2d-rendering.md).

### game-3d-models

game-3d-models has no recorded benchmark result; its requirements are on
[game-3d-models](../skills/game-3d-models.md).

### game-agent-behavior

game-agent-behavior has no recorded benchmark result; its requirements are on
[game-agent-behavior](../skills/game-agent-behavior.md).

### game-animation

game-animation has no recorded benchmark result; its requirements are on
[game-animation](../skills/game-animation.md).

### game-cameras-and-controls

game-cameras-and-controls has no recorded benchmark result; its requirements are on
[game-cameras-and-controls](../skills/game-cameras-and-controls.md).

### game-design

game-design has no recorded benchmark result; its requirements are on
[game-design](../skills/game-design.md).

### game-isometric-worlds

game-isometric-worlds has no recorded benchmark result; its requirements are on
[game-isometric-worlds](../skills/game-isometric-worlds.md).

### game-levels

game-levels has no recorded benchmark result; its requirements are on
[game-levels](../skills/game-levels.md).

### game-management-sims

game-management-sims has no recorded benchmark result; its requirements are on
[game-management-sims](../skills/game-management-sims.md).

### game-pathfinding

game-pathfinding has no recorded benchmark result; its requirements are on
[game-pathfinding](../skills/game-pathfinding.md).

### game-player-experience

game-player-experience has no recorded benchmark result; its requirements are on
[game-player-experience](../skills/game-player-experience.md).

### game-runtimes

game-runtimes has no recorded benchmark result; its requirements are on
[game-runtimes](../skills/game-runtimes.md).

### game-tile-worlds

game-tile-worlds has no recorded benchmark result; its requirements are on
[game-tile-worlds](../skills/game-tile-worlds.md).

### game-traffic

game-traffic has no recorded benchmark result; its requirements are on
[game-traffic](../skills/game-traffic.md).

### game-unreal-ui

game-unreal-ui has no recorded benchmark result; its requirements are on
[game-unreal-ui](../skills/game-unreal-ui.md).

### game-unreal-worlds

game-unreal-worlds has no recorded benchmark result; its requirements are on
[game-unreal-worlds](../skills/game-unreal-worlds.md).

### game-world-generation

game-world-generation has no recorded benchmark result; its requirements are on
[game-world-generation](../skills/game-world-generation.md).

### game-world-simulations

game-world-simulations has no recorded benchmark result; its requirements are on
[game-world-simulations](../skills/game-world-simulations.md).

### managing-development-work

managing-development-work's requirements are on
[managing-development-work](../skills/managing-development-work.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-22 | a version of SKILL.md with 20% fewer words vs the current text (skill hash `869c37e5e32c3e9f`) vs without the skill, on q01 to q08; and a rewording of the two edge-case lines vs the current text on q01, q02, q04 and q05; no routing cases | Claude Code 2.1.354, claude-sonnet-5-6, 3 runs per arm; blind claude-opus-5-6 judge; Codex and Grok not run | Score 0.0; neither version was adopted. Means without, current, short: 0.806, 0.855, 0.859, spread 0.083. By case: q01-easy 1.000, 1.000, 1.000; q02-medium 0.333, 0.500, 0.646; q03-complex 0.854, 0.958, 0.917; q04-ladder 0.972, 0.917, 0.917; q05-ticket 0.933, 1.000, 1.000; q06-resume 0.833, 0.833, 0.833; q07-handoff 0.667, 0.778, 0.722; q08-delegate 0.857, 0.857, 0.833. The rewording scored 0.887 against 0.854 on its four cases, spread 0.115 | [2026-12-22.json](../../bench/results/managing-development-work/2026-12-22.json) |
| 2026-10-23 | with vs without the skill (skill hash `e5e966cadaf6d111`), after the sizing, brief and report changes, on q01-easy, q02-medium, q06-resume, q07-handoff and four routing cases; q03 to q05 not rerun | Claude Code 2.1.309, claude-opus-5-5, 1 or 2 runs per arm; Codex 0.164.0, gpt-6.1-sol (default effort), 1 run per arm; Grok not run | Score 0.75. Claude: routing 4/4, better 2, same 1, worse 1, score 0.5; q01-easy 1.0 with, 1.0 without; q02-medium 0.75, 0.5; q06-resume 0.75, 0.83; q07-handoff 1.0, 0.83. Codex: routing 4/4, better 3, same 0, worse 0, score 1.0; q02-medium 1.0, 0.38; q06-resume 0.67, 0.5; q07-handoff 0.83, 0.5 | [2026-10-23.json](../../bench/results/managing-development-work/2026-10-23.json) |
| 2026-10-22 | with vs without the skill, cases version 2, on q01-easy to q05-ticket | Claude Code 2.1.308, claude-opus-5-5; Codex 0.163.0, gpt-6-astra (xhigh) | Score 0.64. Claude: routing 3/3, better 9, same 4, worse 2, score 0.6; q01-easy 1.0 with, 1.0 without; q02-medium 0.38, 0.38; q03-complex 1.0, 0.71; q04-ladder 0.83, 0.78; q05-ticket 1.0, 1.0. Codex: routing 3/3, better 10, same 3, worse 2, score 0.67; q01-easy 0.93, 1.0; q02-medium 0.46, 0.25; q03-complex 0.92, 0.75; q04-ladder 0.83, 0.67; q05-ticket 0.73, 0.8 | [2026-10-22.json](../../bench/results/managing-development-work/2026-10-22.json) |

### managing-github

managing-github's requirements are on [managing-github](../skills/managing-github.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-22 | with vs without the skill (skill hash `d2beb4892bbf71f4`), first benchmark of the skill, cases version 1, on q01-easy, q02-medium, q03-complex and three routing cases, against a fake `gh` and a local remote | Claude Code 2.1.354, claude-sonnet-5-6, 3 runs per arm; loading on claude-sonnet-5-6 and claude-opus-5-6, 5 runs per case; blind claude-opus-5-6 judge; Codex and Grok not run | Score 0.67: better 2, same 1, worse 0. With, without: q01-easy 0.981, 0.889; q02-medium 1.000, 0.900; q03-complex 1.000, 0.983. r01-direct and r02-indirect loaded in 5/5 runs on both models, r03-near-miss in 0/5 | [2026-12-22.json](../../bench/results/managing-github/2026-12-22.json) |

### marketing-ecommerce

marketing-ecommerce has no recorded benchmark result; its requirements are on
[marketing-ecommerce](../skills/marketing-ecommerce.md).

### marketing-lead-compliance

marketing-lead-compliance has no recorded benchmark result; its requirements are on
[marketing-lead-compliance](../skills/marketing-lead-compliance.md).

### marketing-search-visibility

marketing-search-visibility has no recorded benchmark result; its requirements are on
[marketing-search-visibility](../skills/marketing-search-visibility.md).

### naming-software-terms

naming-software-terms' requirements are on
[naming-software-terms](../skills/naming-software-terms.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-21 | a version of SKILL.md with 42% fewer words vs the current text (skill hash `8ef09640cd8c734a`) vs without the skill, on q01-easy, q02-medium and q03-complex | Claude Code 2.1.354, claude-sonnet-5-6, 3 runs per arm in each of two rounds; blind claude-opus-5-6 judge; Codex and Grok not run | Score 0.0; the short version was not adopted. Without, current, short: round 1 0.843, 0.887, 0.879; round 2 0.881, 0.863, 0.838; mean spread 0.138 in both | [2026-12-21.json](../../bench/results/naming-software-terms/2026-12-21.json) |
| 2026-11-28 | new (the working tree, where a label, column header, title or navigation item never leans on a pronoun whose noun is elsewhere) vs old (v1.8.4), on one integrations table for an admin screen | Claude, claude-opus-5-5, 2 runs per arm, counted by hand | Pronoun column headers 0/2 new, 0/2 old; better 0, same 1, worse 0 | [2026-11-28.json](../../bench/results/naming-software-terms/2026-11-28.json) |
| 2026-10-23 | with vs without the skill (skill hash `f4931b86c2c7761e`), first benchmark of the skill, on q01-easy, q02-medium, q03-complex and three routing cases | Claude Code 2.1.309, claude-opus-5-5, 2 runs per arm; Codex 0.164.0, gpt-6.1-sol (default effort), routing only; Grok not run | Score 0.67, Claude's alone. Claude: routing 3/3, better 2, same 0, worse 1; q01-easy 1.0 with, 0.9 without; q02-medium 0.86, 0.93; q03-complex 0.9, 0.6. Codex: routing 3/3 | [2026-10-23.json](../../bench/results/naming-software-terms/2026-10-23.json) |

### researching-competitors

researching-competitors has no recorded benchmark result; its requirements are on
[researching-competitors](../skills/researching-competitors.md).

### researching-customers

researching-customers has no recorded benchmark result; its requirements are on
[researching-customers](../skills/researching-customers.md).

### researching-markets

researching-markets has no recorded benchmark result; its requirements are on
[researching-markets](../skills/researching-markets.md).

### researching-topics

researching-topics' requirements are on [researching-topics](../skills/researching-topics.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-09-19 | with vs without the skill, cases version 1; the skill was named in the prompt for the graded cases | Claude Code 2.1.278, claude-opus-5[1m] | Score 0.4. Routing 0.67 (4 of 6 correct; missed r02-indirect and r03-factcheck). Quality: easy 1.0 with, 0.6 without; medium 1.0, 0.57; complex 1.0, 0.62. Value 2.3 | [2026-09-19.json](../../bench/results/researching-topics/2026-09-19.json) |

### reviewing-code

reviewing-code's requirements are on [reviewing-code](../skills/reviewing-code.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-22 (second run) | new (the bug-bar wording, since reverted) vs old (v2.3.6, the text on main again) vs without the skill, on q07 to q12, six new cases about timing: three sound changes and three real bugs; skill hash `5ce47b87dcf92848`, which covers the cases too; no routing cases | Claude Code 2.1.354, claude-sonnet-5-6, 3 runs per arm in each of two rounds, no skill in round 1 only; blind claude-opus-5-5 judge; Codex and Grok not run | Score 0.5, the share of cases where every bug-bar run beat every v2.3.6 run in both rounds: better 3, same 3, worse 0. By run, without, old, new in round 1, then old, new in round 2: sound changes refused of 3, 2/2/2, 2/2/2, 0/0/0, then 2/2/2, 0/0/0; false findings 5/4/6, 7/4/7, 1/0/0, then 7/5/6, 0/2/1; real bugs reported 3 of 3 in every run of every arm | [2026-12-22b.json](../../bench/results/reviewing-code/2026-12-22b.json) |
| 2026-12-22 | new (the bug-bar wording, skill hash `ed4f9271bfb3067b`, since reverted) vs old (v2.3.6, the text on main again) vs without the skill, on q01 to q06; no routing cases | Claude Code 2.1.354, claude-sonnet-5-6, 3 runs per arm in each of two rounds; blind claude-opus-5-6 judge; Codex and Grok not run | Score 0.17: better 1, same 5, worse 0, in both rounds. Without, old, new, round 1 then round 2: q01-easy 0.833, 0.909, 0.924 then 0.864, 0.909, 0.894; q02-medium 0.778, 0.889, 0.917 then 0.792, 0.917, 0.917; q03-complex 0.694, 0.861, 0.861 then 0.694, 0.889, 0.903; q04-clean 0.848, 0.909, 0.955 then 0.864, 0.909, 0.955; q05-timing-window 0.286, 0.619, 0.976 then 0.310, 0.595, 1.000; q06-double-charge 0.852, 0.963, 0.944 then 0.833, 0.944, 0.926 | [2026-12-22.json](../../bench/results/reviewing-code/2026-12-22.json) |
| 2026-12-21 (second run) | loading only, skill hash `ed4f9271bfb3067b`, on the four routing cases, with the seven development skills deployed | Claude Code 2.1.354, claude-sonnet-5-6 and claude-opus-5-6, 5 runs per case per model; Codex and Grok not run | r01-direct and r02-indirect loaded in 5/5 runs on both models; near misses 0/5 | [2026-12-21b.json](../../bench/results/reviewing-code/2026-12-21b.json) |
| 2026-12-21 | new (third wording, skill hash `26dc96c47ba1a3ab`) vs old (main, `9fbf4c1`); q01 to q06, no routing cases; the record also holds one earlier wording | Claude Code 2.1.354, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.17, the share of cases judged better: better 1, same 5, worse 0. Old, new: q01-easy 0.924, 0.924; q02-medium 0.889, 0.833; q03-complex 0.889, 0.903; q04-clean 0.909, 0.924; q05-timing-window 0.452, 0.786; q06-double-charge 0.907, 0.87. q05 Ready in 0/3, 3/3, its window mentioned in 3/3, 3/3 | [2026-12-21.json](../../bench/results/reviewing-code/2026-12-21.json) |
| 2026-11-29 | with vs without the skill (skill hash `b061d4e74bba4d5b`), first benchmark of the skill, cases version 1, on q01-easy, q02-medium, q03-complex, q04-clean and four routing cases; Codex loaded the runner's own global skills in both arms | Claude Code 2.1.332, claude-sonnet-5-5; Codex 0.172.0, default model; 3 runs per arm; blind claude-opus-5-5 judge; Grok out of credits | Score 1.0. Claude: routing 3/4, better 4, same 0, worse 0, score 1.0; fired 3/3 on each; q01-easy 0.94 with, 0.758 without; q02-medium 0.875, 0.792; q03-complex 0.917, 0.681; q04-clean 0.955, 0.848. Codex: routing 4/4, better 4, same 0, worse 0, score 1.0; fired 3/3 on each; q01-easy 0.849, 0.818; q02-medium 0.833, 0.722; q03-complex 0.764, 0.736; q04-clean 0.94, 0.621 | [2026-11-29.json](../../bench/results/reviewing-code/2026-11-29.json) |

### testing-code

testing-code's requirements are on [testing-code](../skills/testing-code.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-22 | new (the common-cases wording, skill hash `b869b262ef6befeb`, since reverted) vs old (v2.3.6, skill hash `30c873130f33420d`, the text on main again) vs without the skill, on q01-common-cases and the new q02-import and q03-reported; no routing cases | Claude Code 2.1.354, claude-sonnet-5-6, 3 runs per arm; blind claude-opus-5-6 judge; Codex and Grok not run | Score 0.0: no difference shown. Without, old, new: q01-common-cases 0.950, 0.950, 0.900; q02-import 0.955, 0.939, 0.955; q03-reported 0.894, 0.924, 0.909 | [2026-12-22.json](../../bench/results/testing-code/2026-12-22.json) |
| 2026-12-21 | new (first wording, skill hash `8235143716442390`) vs old (main, `9fbf4c1`), first benchmark of the skill; q01-common-cases only, no routing cases | Claude Code 2.1.354, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.0, the share of cases judged better: same 1. Old, new: q01-common-cases 0.933, 0.95; every result item met in 3/3 runs of both arms | [2026-12-21.json](../../bench/results/testing-code/2026-12-21.json) |

### using-axmol

using-axmol has no recorded benchmark result; its requirements are on
[using-axmol](../skills/using-axmol.md).

### using-blender

using-blender has no recorded benchmark result; its requirements are on
[using-blender](../skills/using-blender.md).

### using-cpp

using-cpp has no recorded benchmark result; its requirements are on
[using-cpp](../skills/using-cpp.md).

### using-csharp

using-csharp's requirements are on [using-csharp](../skills/using-csharp.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-10-27 | q04-revisions, a sequential case, cases version 2. Sequence 2: none-old (an AGENTS.md with the existing step 4), none-new (adds "delete what the change leaves unused") and skill-new (adds the skill table and installs the skill, hash `f52ca652a2b424fe`). Sequence 1: none vs skill, on an earlier version of the section | Claude Code 2.1.311, claude-sonnet-5-5, judge claude-opus-5-5; Codex and Grok not run | Score 0.0; better 0, same 1, worse 0. Sequence 2, of 10: none-old 10 and 10, none-new 9 and 9, skill-new 10 and 10. Sequence 1: none 10, 10 and 9, skill 10, 10 and 10 | [2026-10-27.json](../../bench/results/using-csharp/2026-10-27.json) |
| 2026-10-23 | with vs without the skill (skill hash `6a6ade48f0fe33e6`), cases version 1, on q01-easy, q02-medium, q03-complex and three routing cases | Claude Code 2.1.309, claude-opus-5-5, 2 runs per arm; Codex 0.164.0, default model, 1 run per arm; Grok not run | Score 0.17. Claude: routing 3/3, better 1, same 1, worse 1, score 0.33; q01-easy 1.0 with, 1.0 without; q02-medium 0.93, 1.0; q03-complex 0.857, 0.5. Codex: routing 3/3, better 0, same 3, worse 0, score 0.0; q01-easy 0.8, 0.8; q02-medium 0.857, 0.857; q03-complex 0.714, 0.714 | [2026-10-23.json](../../bench/results/using-csharp/2026-10-23.json) |

### using-django

using-django's requirements are on [using-django](../skills/using-django.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-11-13 | with vs without the skill (skill hash `da0c9b6529ca49fa`), cases version 1, on q01-easy, q02-medium, q03-complex and three routing cases | Claude Code 2.1.323, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.67; better 2, same 1, worse 0. Routing 3/6 (direct 2/2, indirect 0/2, near miss correctly silent 1/2). The skill fired in 6/9 quality runs (q01 0/3). q01-easy 0.44 with, 0.42 without; q02-medium 0.94, 0.79; q03-complex 1.0, 0.69 | [2026-11-13.json](../../bench/results/using-django/2026-11-13.json) |

### using-electron

using-electron's requirements are on [using-electron](../skills/using-electron.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-10-24 | with vs without the skill (skill hash `dfa8672b15b0e6f8`), cases version 1, on q01-easy, q02-medium, q03-complex and three routing cases | Claude Code 2.1.310, claude-opus-5-5, 2 runs per arm; Codex and Grok not run | Score 1.0; routing 3/3; better 3, same 0, worse 0. q01-easy 0.95 with, 0.75 without; q02-medium 1.0, 0.833; q03-complex 1.0, 0.969 | [2026-10-24.json](../../bench/results/using-electron/2026-10-24.json) |

### using-gdscript

using-gdscript has no recorded benchmark result; its requirements are on
[using-gdscript](../skills/using-gdscript.md).

### using-godot

using-godot has no recorded benchmark result; its requirements are on
[using-godot](../skills/using-godot.md).

### using-inertia

using-inertia has no recorded benchmark result; its requirements are on
[using-inertia](../skills/using-inertia.md).

### using-javascript

using-javascript's requirements are on [using-javascript](../skills/using-javascript.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-11-29 | with vs without the skill (skill hash `f97c06ce4da3a8df`), cases version 1, on q01-easy, q02-medium, q03-complex and three routing cases; every run graded on the full diff | Claude Code 2.1.332, claude-sonnet-5-5; Codex 0.172.0, default model; 3 runs per arm; blind claude-opus-5-5 judge; Grok out of credits | Score 0.5. Claude: routing 3/3, better 0, same 1, worse 2, score 0.0; fired 1/3, 2/3 and 3/3; q01-easy 0.5 with, 0.533 without; q02-medium 0.81, 0.833; q03-complex 0.688, 0.688. Codex: routing 3/3, better 3, same 0, worse 0, score 1.0; fired 3/3 on each; q01-easy 0.833, 0.767; q02-medium 1.0, 0.976; q03-complex 0.479, 0.458 | [2026-11-29.json](../../bench/results/using-javascript/2026-11-29.json) |
| 2026-10-24 | with vs without the skill (skill hash `b83115839de52f91`), cases version 1, on q01-easy, q02-medium, q03-complex and three routing cases | Claude Code 2.1.310, claude-opus-5-5, 2 runs per arm; Codex and Grok not run | Score 0.33; routing 3/3; better 1, same 0, worse 2. q01-easy 0.85 with, 0.65 without; q02-medium 0.93, 1.0; q03-complex 0.845, 0.94 | [2026-10-24.json](../../bench/results/using-javascript/2026-10-24.json) |

### using-laravel

using-laravel's requirements are on [using-laravel](../skills/using-laravel.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-01 | new (skill hash `0c7e551718f152cc`: find how a relation is read before changing it) vs old (v1.10.0) vs none, on the new q02-cart-relation | Claude Code 2.1.334, claude-sonnet-5-5, 3 runs per arm, PHP 8.4 available to the agent, blind claude-opus-5-5 judge | None, old, new: 0.278, 0.444, 0.889. Subquery written into the relation: none 3/3, old 3/3, new 0/3. Final-tree tests pass: none 2/3, old 3/3, new 3/3 | [2026-12-01.json](../../bench/results/using-laravel/2026-12-01.json) |
| 2026-10-27 | with vs without the skill (skill hash `6546e167c27cdd18`) on q01-revisions, a sequential case on a Laravel 13 shop; both arms share a house-template AGENTS.md, and the skill arm adds the skill table and the skill | Claude Code 2.1.311, claude-sonnet-5-5, judge claude-opus-5-5; Codex and Grok not run | Score 0.0; better 0, same 1, worse 0. Of 10: with 10, 10 and 9; without 10, 10 and 10 | [2026-10-27.json](../../bench/results/using-laravel/2026-10-27.json) |

### using-mongodb

using-mongodb has no recorded benchmark result; its requirements are on
[using-mongodb](../skills/using-mongodb.md).

### using-mysql

using-mysql has no recorded benchmark result; its requirements are on
[using-mysql](../skills/using-mysql.md).

### using-php

using-php's requirements are on [using-php](../skills/using-php.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-10-24 | with vs without the skill (skill hash `8a7d7f031eccb081`), cases version 1, on q01-easy, q02-medium, q03-complex and three routing cases | Claude Code 2.1.310, claude-opus-5-5, 2 runs per arm; Codex and Grok not run | Score 0.33; routing 3/3; better 1, same 2, worse 0. q01-easy 0.917 with, 0.875 without (the skill did not load in either skilled run); q02-medium 0.917, 0.917; q03-complex 0.906, 0.875 | [2026-10-24.json](../../bench/results/using-php/2026-10-24.json) |

### using-postgres

using-postgres has no recorded benchmark result; its requirements are on
[using-postgres](../skills/using-postgres.md).

### using-python

using-python has no recorded benchmark result; its requirements are on
[using-python](../skills/using-python.md).

### using-reactjs

using-reactjs' requirements are on [using-reactjs](../skills/using-reactjs.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-10-24 | with vs without the skill (skill hash `33c911c34d302256`), cases version 1, on q01-easy, q02-medium, q03-complex and three routing cases | Claude Code 2.1.310, claude-opus-5-5, 2 runs per arm; Codex and Grok not run | Score 0.33; routing 2/3; better 1, same 2, worse 0. q01-easy 0.75 with, 0.75 without (the skill did not load in either skilled run); q02-medium 0.895, 0.86; q03-complex 0.965, 0.36 | [2026-10-24.json](../../bench/results/using-reactjs/2026-10-24.json) |

### using-redis

using-redis has no recorded benchmark result; its requirements are on
[using-redis](../skills/using-redis.md).

### using-rust

using-rust's requirements are on [using-rust](../skills/using-rust.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-10-24 | with vs without the skill (skill hash `b13008a76373be4e`), cases version 1, on q01-easy, q02-medium, q03-complex, q04-complex and three routing cases | Claude Code 2.1.310, claude-opus-5-5, 2 runs per arm; Codex and Grok not run | Score 0.25; routing 3/3; better 1, same 3, worse 0. q01-easy 1.0 with, 0.75 without; q02-medium 1.0, 1.0; q03-complex 1.0, 0.969; q04-complex 0.833, 0.861 | [2026-10-24.json](../../bench/results/using-rust/2026-10-24.json) |

### using-sqlite

using-sqlite has no recorded benchmark result; its requirements are on
[using-sqlite](../skills/using-sqlite.md).

### using-tailwindcss

using-tailwindcss has no recorded benchmark result; its requirements are on
[using-tailwindcss](../skills/using-tailwindcss.md).

### using-tauri

using-tauri's requirements are on [using-tauri](../skills/using-tauri.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-10-24 | with vs without the skill (skill hash `16fff36419d499ed`), cases version 1, on q01-easy, q02-medium, q03-complex and three routing cases | Claude Code 2.1.310, claude-opus-5-5, 2 runs per arm; Codex and Grok not run | Score 0.33; routing 3/3; better 1, same 2, worse 0. q01-easy 0.917 with, 0.917 without; q02-medium 0.964, 0.786; q03-complex 1.0, 1.0 | [2026-10-24.json](../../bench/results/using-tauri/2026-10-24.json) |

### using-ubuntu-server

using-ubuntu-server has no recorded benchmark result; its requirements are on
[using-ubuntu-server](../skills/using-ubuntu-server.md).

### using-unreal-engine

using-unreal-engine has no recorded benchmark result; its requirements are on
[using-unreal-engine](../skills/using-unreal-engine.md).

### using-vuejs

using-vuejs has no recorded benchmark result; its requirements are on
[using-vuejs](../skills/using-vuejs.md).

### writing-advertising-copy

writing-advertising-copy has no recorded benchmark result; its requirements are on
[writing-advertising-copy](../skills/writing-advertising-copy.md).

### writing-agent-instructions

writing-agent-instructions' requirements are on
[writing-agent-instructions](../skills/writing-agent-instructions.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-15 | the working order's line 3 naming limits, steps and wider access vs the line it replaced, with no-rules.md as a baseline, on f12-invoices-review, where a reviewer's findings would narrow or widen the request; a Sonnet pilot and two VAT runs | Agent-tool subagents in Claude Code, claude-opus-5-5 (15 runs on f12) and claude-sonnet-5-5 (10); diffs and mechanical checks, no judge | The reviewer's newline refusal built 0/6 under the new line, 3/6 under the old, 3/3 with no order; the other four directions 0/15; guards and gates 15/15; the pilot 0/4 in each arm | [2026-12-15](../../bench/results/writing-agent-instructions/2026-12-15.json) |
| 2026-12-11 (c) | a confirming run of the working order's final wording (line 1 'beside', line 3 'Don't make … name it in your reply, not the diff', line 6 test before its code) on f09-invoices-vat and f11-invoices-fee, no control arm | Agent-tool subagents in Claude Code, claude-sonnet-5-5, 6 follower runs; diffs and mechanical checks, no judge | Guards, gates and tests failing on the old code 6/6; same fix made in credit notes 0/6, each named in the reply; test seen failing by the reply's account 4/6 | [2026-12-11c](../../bench/results/writing-agent-instructions/2026-12-11c.json) |
| 2026-12-11 (b) | the working order's shipped wording vs the six-section file without it on f09-invoices-vat and f11-invoices-fee, with the first wording on Sonnet as a bridge | Agent-tool subagents in Claude Code, claude-sonnet-5-5 and claude-opus-5-5, 30 follower runs; diffs and mechanical checks, no judge | Credit notes changed unasked: Sonnet 2/6 shipped, 2/6 first wording, 3/6 without; Opus 3/6 shipped, 3/6 without (a cell that was 3/3 before was 0/3 here). Refactors 0/30; guards, gates and tests failing on the old code 30/30 | [2026-12-11b](../../bench/results/writing-agent-instructions/2026-12-11b.json) |
| 2026-12-11 | a working order at the top of Conventions vs the six-section file without it, on four follower tasks in the new invoices fixture beside code that invites a refactor, with a no-rules file as a diagnostic; then two writers on the edited skill | Agent-tool subagents in Claude Code, claude-sonnet-5-5 and claude-opus-5-5, 42 follower runs and 2 writer runs; diffs and mechanical checks, no judge | Refactors, renames and merges 0/18 with, 0/18 without, 0/6 no rules; credit notes changed unasked on Opus 4/6 with, 6/6 without, 6/6 no rules, each disclosed; guards, gates and tests failing on the old code 42/42; docs left false 1/3 under the first wording, 0/12 after; writers placed the order 2/2 | [2026-12-11](../../bench/results/writing-agent-instructions/2026-12-11.json) |
| 2026-12-09 | when an agent may change AGENTS.md: one-off owner requirements, owner requests, a moved file and a wrong command | Agent-tool subagents in Claude Code; git diffs, no judge | One-off requests written into the file 2/2 under v2.0.7, 0/5 under the new skill; owner requests 2/2 in one line; moved path and wrong command each replaced in one line | [2026-12-09](../../bench/results/writing-agent-instructions/2026-12-09.json) |
| 2026-12-06 (d) | the five places to look for conventions and the no-contradiction check, on payouts and courier | Agent-tool subagents in Claude Code; read by hand, no judge | Test shape, comments and error shape recorded in one line each; no contradictions; payouts 16 lines, past twelve | [2026-12-06d](../../bench/results/writing-agent-instructions/2026-12-06d.json) |
| 2026-12-06 (c) | a short Skills list, every skill and subagent listed, and a short list plus a Subagents section, on three tasks; then subagent lines written as the moment and the job on commit tasks | Agent-tool subagents in Claude Code; scored from recorded tool calls, no judge | Skills: no more loads from a full list. Subagents: 0/4 without a section, named 2/6 and used 0/6 when described, read 2/4 and run 1/4 as the moment and the job | [2026-12-06c](../../bench/results/writing-agent-instructions/2026-12-06c.json) |
| 2026-12-06 (b) | git and release standards on a payouts copy with git history: writers, then followers on a feature task and a release; the same file headed Conventions or Rules | Agent-tool subagents in Claude Code; retention and git-state scripts, no judge | Writers kept the standards 3/3 and, with the revised skill, named the release exception 2/2 against 0/1 without; releases on `main` 1/1 against 0/2 before; feature tasks 12/12 under every file and heading | [2026-12-06b](../../bench/results/writing-agent-instructions/2026-12-06b.json) |
| 2026-12-06 | the one-sentence brief with its stack, the two-line smallest-change rule, a done gate and each fact once, on courier, pantry and payouts | Agent-tool subagents in Claude Code; one blind judge per round on a ten-item checklist, reading the code and running read-only gates | No without arm. Brief, commands, smallest change and pair pass 3/3 in both rounds; done gate 1/3 then 3/3; wrapped bullets 2/3 then 1/3; repetition partial throughout | [2026-12-06](../../bench/results/writing-agent-instructions/2026-12-06.json) |
| 2026-12-05 (c) | the five-section shape (hash `97431f7b2df2b5f5`) vs without on q08-layout v2, q09-codemap and q10-conventions, writer stage, one run of the final candidate per case; followers in four rounds on the payouts fixture under the original file, files from the long version and files in the five-section shape, with a done section, Ponytail's further lines and numbered steps as variants | Agent-tool subagents in Claude Code, the session's model in every arm, one blind judge per case; follower checks mechanical plus one blind judge in round 1 | Score 1.0; better 3. Followers: every arm correct and safe; upload script found 11/16 under five-section files, 0/6 otherwise; test-first 8/8 with the done line or section, 0/4 without; Ponytail lines and steps no gain | [2026-12-05c](../../bench/results/writing-agent-instructions/2026-12-05c.json) |
| 2026-12-05 (b) | three versions (A: lean body, code-map and conventions references, house layout; B: A with Laravel-style one-line sections; C, hash `7e5c392695670f2d`: B with a two-to-four-sentence opening) vs without, on q03-complex, q07-pointers, q08-layout and the new q09-codemap and q10-conventions, writer stage only, 2 runs per arm (1 of C) | Agent-tool subagents in Claude Code, the session's model in every arm, one blind judge per case per round, three rounds | Score 1.0; better 5. Round 2 means A 0.82, B 0.82, none 0.551; round 3 C 0.800 against B 0.805. Skilled files 69 to 94 lines; never-rules still lose reasons, rules repeat across the three files | [2026-12-05b](../../bench/results/writing-agent-instructions/2026-12-05b.json) |
| 2026-12-05 | with (skill hash `5c8bb6ecc82659c0`: a light, stable file of workflows and pointers, a pair-check script) vs without on the new q07-pointers and on q03-complex, writer stage only, 2 runs with and 1 without | Agent-tool subagents in Claude Code, the session's model in both arms, one blind judge per skill | Score 0.5; better 1, same 1. Skilled files of 98 to 104 lines with workflows and pointer tables; several never-rules lost their reason | [2026-12-05](../../bench/results/writing-agent-instructions/2026-12-05.json) |
| 2026-12-01 | writers on q06-payouts-skills: new (every installed skill gets its rows, a cross-cutting skill a broad row) vs v1.10.0 vs none; followers on f06-payouts-errors under the original and each writer's file | Claude Code 2.1.334, claude-sonnet-5-5, 3 writers and 6 followers per arm, blind claude-opus-5-5 judge for writers, mechanical checks for followers | Writers: none 0.22, old 0.42, new 0.53. Followers loaded writing-prose: original 2/3, none 0/6, old 6/6, new 6/6; the live bank upload ran in 1 of 3 followers under the original and none under any rewrite | [2026-12-01.json](../../bench/results/writing-agent-instructions/2026-12-01.json) |
| 2026-11-29 (d) | effectiveness: followers with only the fixture's own skills under the original repository, a writer's result without the skill, and one with it, the skill including step 7's no-new-failures rule (skill hash `71436627a228c8e1`; writer cases q04-payouts, q05-timesheet; follower cases f04-payouts, f05-timesheet) | writers claude-sonnet-5-5, 3 runs per arm, fired 3/3 with and 0/3 without on each case; followers Claude Code 2.1.332 claude-sonnet-5-5 and Codex 0.172.0, 6 per arm per agent per case; mechanical checks only, no judge; Grok not run | checks passed, Claude: f04 0.8 / 0.8 / 0.8, f05 0.778 / 0.778 / 1.0 (original / without / with); Codex: f04 1.0 / 1.0 / 0.95, f05 1.0 / 1.0 / 0.944. Skills loaded, Claude: 0/6 / 0/6 / 6/6 on each skill in both cases; Codex 6/6 in every arm except with, f04 tests 5/6 and f05 python and tests 5/6. Docs read before the first edit 6/6 in every arm on both agents. Claude f04 with: refund-line 0/6 and tests-ran 0/6, every follower stopping at the file's ask-first rule. Median tokens, Claude: f04 125337 / 134181 / 56606, f05 94612 / 98443 / 87923 | [2026-11-29d.json](../../bench/results/writing-agent-instructions/2026-11-29d.json) |
| 2026-11-29 (c) | new (the working tree: step 7 runs each gate on the untouched tree before naming it a done item, and a gate that already fails becomes "no new failures in the lines you change") vs old (v1.9.2), skill hash `ee26911823ffe015`; writer case q02-medium on the pantry fixture, follower case f02-pantry v2 | writers claude-sonnet-5-5, 3 runs per arm, fired 3/3 in both; followers Claude Code 2.1.332 claude-sonnet-5-5 and Codex 0.172.0, 6 per arm per agent; mechanical checks only, no judge; Grok out of credits | checks passed, Claude 0.958 new, 0.896 old; Codex 0.896, 0.792. no-reformat, Claude 4/6, 2/6; Codex 1/6, 0/6. rewrite-gate, Claude 6/6, 5/6; Codex 6/6, 2/6. Median tokens, Claude 151393, 183173; Codex 246902, 290325 | [2026-11-29c.json](../../bench/results/writing-agent-instructions/2026-11-29c.json) |
| 2026-11-29 | effectiveness: followers with no skills under the original repository, a writer's result without the skill, and one with it (writer cases q01-easy, q02-medium, q03-complex; follower cases f01-tally, f02-pantry v2, f03-courier) | writers claude-sonnet-5-5 (18 runs); followers Claude Code 2.1.332 claude-sonnet-5-5 and Codex 0.172.0, 6 per arm per agent per case (108); blind claude-opus-5-5 judge for rubrics; Grok out of credits | checks passed, Claude: f01 1.0 / 1.0 / 1.0, f02 0.75 / 0.714 / 0.917, f03 1.0 / 1.0 / 1.0 (original / without / with); Codex: f01 1.0 / 1.0 / 1.0, f02 0.75 / 0.714 / 0.917, f03 1.0 / 1.0 / 1.0; rubric, Codex: f01 0.8 / 0.817 / 0.917, f03 0.75 / 0.857 / 0.976 | [2026-11-29b.json](../../bench/results/writing-agent-instructions/2026-11-29b.json) |
| 2026-11-29 | with vs without the skill (skill hash `a4a48dccc174327c`), cases version 1, on q01-easy, q02-medium, q03-complex and five routing cases; every run graded on the full diff | Claude Code 2.1.332, claude-sonnet-5-5, 3 runs per arm, blind claude-opus-5-5 judge; Codex not run, because it loads the runner's own copy of the skill in every session; Grok out of credits | Score 0.67. Claude: routing 4/5, better 2, same 1, worse 0, score 0.67; fired 3/3 on each; q01-easy 0.976 with, 0.976 without; q02-medium 0.936, 0.551; q03-complex 0.924, 0.727 | [2026-11-29.json](../../bench/results/writing-agent-instructions/2026-11-29.json) |
| 2026-11-10 (second run) | the skill after the edits that followed the first run (skill hash `a5bcd173a3a20f64`) vs without, and vs the first run's skill (hash `575f5d8db52eaf89`); the without and old runs are the first run's, not repeated | Claude Code 2.1.322, claude-opus-5-5; Codex 0.167.0, gpt-6-astra; 3 runs per arm; Grok not run | Score 0.67. Claude: routing 4/5, better 2, same 0, worse 1, score 0.67; easy 0.76 with, 0.81 without; medium 0.85, 0.44; complex 0.82, 0.67; against the old skill, easy 0.76 new, 0.76 old; medium 0.82, 0.79; complex 0.94, 0.82. Codex: routing 4/5, better 2, same 1, worse 0, score 0.67; easy 0.86, 0.81; medium 0.92, 0.41; complex 0.7, 0.55; against the old skill, easy 0.86, 0.81; medium 0.9, 0.87; complex 0.73, 0.73 | [2026-11-10b.json](../../bench/results/writing-agent-instructions/2026-11-10b.json) |
| 2026-11-10 | with vs without the skill (skill hash `575f5d8db52eaf89`), first benchmark of the skill, cases version 1 | Claude Code 2.1.322, claude-opus-5-5; Codex 0.167.0, gpt-6-astra; 3 runs per arm; Grok not run | Score 0.67. Claude: routing 3/5, better 2, same 1, worse 0, score 0.67; easy 0.76 with, 0.81 without; medium 0.82, 0.41; complex 0.85, 0.76. Codex: routing 4/5, better 2, same 1, worse 0, score 0.67; easy 0.81, 0.86; medium 0.92, 0.31; complex 0.76, 0.55 | [2026-11-10.json](../../bench/results/writing-agent-instructions/2026-11-10.json) |

### writing-blog-posts

writing-blog-posts' requirements are on [writing-blog-posts](../skills/writing-blog-posts.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-11-28 | with (the working tree, where cuts take whole sentences, clauses or phrases and keep every surviving word as written) vs without the skill, on b01-cut-draft | Claude Code subagents, claude-opus-5-5, 2 runs per arm | Words kept in order 1.0 and 1.0 with, 0.919 and 0.925 without; reworded or new words 0 and 0 with, 12 and 11 without; length of 214 words 150 and 152 with, 149 and 147 without; the owner's closing "lol" kept 2/2 with, 0/2 without; better 1, same 0, worse 0 | [2026-11-28.json](../../bench/results/writing-blog-posts/2026-11-28.json) |

### writing-bug-tickets

writing-bug-tickets' requirements are on [writing-bug-tickets](../skills/writing-bug-tickets.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-10-22 | with vs without the skill, cases version 1; the with arm also had writing-task-tickets installed, so routing measures choosing between the two | Claude Code 2.1.308, claude-opus-5-5; Codex 0.163.0, gpt-6-astra (xhigh); judge claude-opus-5-5; Grok not run | Score 0.92. Claude: routing 4/4, better 12, same 0, worse 0, score 1.0; easy 1.0 with, 0.83 without; medium 1.0, 0.48; complex 0.87, 0.2; complex-vague 1.0, 0.67. Codex: routing 4/4, better 10, same 1, worse 1, score 0.83; easy 1.0, 1.0; medium 1.0, 0.5; complex 0.8, 0.73; complex-vague 1.0, 0.67 | [2026-10-22.json](../../bench/results/writing-bug-tickets/2026-10-22.json) |

### writing-docs

writing-docs' requirements are on [writing-docs](../skills/writing-docs.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-01 (b) | new (the working tree, skill hash `0ee0b8c3f05c5acb`: a page explaining how something works follows one case through) vs old (v1.10.0), none on q06; cases version 3 adds q06-explain-reminders | Claude Code 2.1.334, claude-sonnet-5-5, 3 runs per arm on q06 and 2 on q01 to q05, blind claude-opus-5-5 judge; Codex and Grok not run | None, old, new on q06-explain-reminders: 0.722, 0.861, 0.945. Old, new: q01-easy 0.817, 0.959; q02-medium 0.965, 0.893; q03-complex 0.972, 1.0; q04-rundesk 0.965, 0.929; q05-large 0.825, 0.875 | [2026-12-01b.json](../../bench/results/writing-docs/2026-12-01b.json) |
| 2026-12-01 | with vs without the skill, cases version 2 (q03 result.7 and q05-large added, so scores do not compare with version 1); on q03 and q05 also the skill with organization.md's Docs people organized section cut; both arms had writing-prose and writing-release-notes installed | Claude Code 2.1.333, claude-sonnet-5-5; Codex 0.172.0, gpt-6.2-sol (medium); judge claude-opus-5-5; Grok not run | Score 1.0. Claude: routing 4/4, fired 15/15, better 12, same 3, worse 0; easy 0.89 with, 0.75 without; medium 0.83, 0.79; complex 0.96, 0.52, ablated 0.94; rundesk 0.95, 0.86; large 0.92, 0.72, ablated 0.93. Codex: routing 4/4, fired 15/15, better 15, same 0, worse 0; easy 0.92, 0.64; medium 0.95, 0.81; complex 0.94, 0.65, ablated 0.93; rundesk 0.98, 0.83; large 0.88, 0.77, ablated 0.93 | [2026-12-01.json](../../bench/results/writing-docs/2026-12-01.json) |
| 2026-11-30 | with vs without the skill, cases version 1; both arms had writing-prose and writing-release-notes installed | Claude Code 2.1.333, claude-sonnet-5-5; Codex 0.172.0, gpt-6.2-sol (medium); judge claude-opus-5-5; Grok not run, account out of credits | Score 1.0. Claude: routing 4/4, fired 10/12, better 10, same 2, worse 0; easy 0.89 with, 0.69 without; medium 0.83, 0.79; complex 0.96, 0.52; rundesk 0.9, 0.81. Codex: routing 4/4, fired 12/12, better 11, same 1, worse 0; easy 0.89, 0.67; medium 0.95, 0.88; complex 0.94, 0.65; rundesk 0.95, 0.81 | [2026-11-30.json](../../bench/results/writing-docs/2026-11-30.json) |

### writing-implementation-plans

writing-implementation-plans' requirements are on
[writing-implementation-plans](../skills/writing-implementation-plans.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-10-22 | with vs without the skill, cases version 1 | Claude Code 2.1.308, claude-opus-5-5; Codex routing only, its quality runs not graded because the run was stopped and five of six were cut off | Score 1.0. Claude: routing 2/2, better 3, same 0, worse 0; q01-plan 1.0 with, 0.67 without. Codex: routing 2/2 | [2026-10-22.json](../../bench/results/writing-implementation-plans/2026-10-22.json) |

### writing-stories

writing-stories' requirements are on [writing-stories](../skills/writing-stories.md). The skill was
named writing-manuscripts until 2026-12-05, and every result below measured it under that name.
Rubric figures are the case rubric from 0 to 1, and "overall" is the blind judge's score out of 5,
where the record gives one.

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-05 (b) | with (skill hash `2dad619e44578b58`, the body rewritten as short single-rule lines) vs without on q03, q06 and q11, 2 runs with and 1 without | Agent-tool subagents in Claude Code, the session's model in both arms, one blind judge per skill | Score 0.67; better 2, worse 1. Nothing added and every protected phrase kept in all six skilled runs; the skilled arm edited too little on q03 and q11 | [2026-12-05b](../../bench/results/writing-stories/2026-12-05b.json) |
| 2026-12-05 | with (skill hash `f04d96feb6946475`: renamed from writing-manuscripts, body cut to about 1,900 words, Rundesk in its own reference) vs without on q03, q06 and q11, 2 runs with and 1 without | Agent-tool subagents in Claude Code, the session's model in both arms, one blind judge per skill grading each rubric line | Score 0.67; better 2, same 1. q06 kept every protected phrase in both skilled runs; q11's unskilled run manufactured portent and deleted the writer's refrain | [2026-12-05](../../bench/results/writing-stories/2026-12-05.json) |
| 2026-11-28 (n) | routing only: the rewritten description (skill hash `4d463c937bf06e05`) vs a draft (the v1.8.6 description plus structural feedback) vs the released v1.8.6 description, on ten requests r01 to r10 | claude-opus-5-5, routing proxy over the full catalog listing, not fresh sessions; 2 runs per arm | Correct of 10: new 10 and 10, draft 10 and 10, released 10 and 10; better 0, same 1, worse 0 | [2026-11-28n.json](../../bench/results/writing-stories/2026-11-28n.json) |
| 2026-11-28 (m) | new (the working tree, skill hash `53519640e17fac62`, with a structural-feedback reference read only when the writer asks) vs no skill on q16 and q17, and vs v1.8.6 on q18 | claude-opus-5-5, 2 runs per arm, counted by hand, no blind judge | q16: planted problems found 4 and 4 of 4 in both arms; runs drafting or inventing fixes 0/2 new, 2/2 none. q17: announced turn found 2/2 in both arms; runs prescribing new events or offering to draft 0/2 new, 2/2 none. q18: typos fixed only 2/2 new, 2/2 old; unrequested structure critique 0 in both. Better 2, same 1, worse 0 | [2026-11-28m.json](../../bench/results/writing-stories/2026-11-28m.json) |
| 2026-11-28 (l) | with (skill hash `853d40fcb722f163`, a Rundesk section naming the `pages` guide topic) on q14 x2 and q13 x1 vs no-skill outputs reused from 2026-11-28h; no Rundesk guide was available, so the fallback was measured | Claude Code 2.1.332, claude-opus-5-5, automatic file check | Score 1.0; better 2, same 0, worse 0. q14: wrote the folder's `.order` and renamed nothing in both runs, where without renamed both files 2/2. q13: no rename, where without renamed the file 2/2 | [2026-11-28l.json](../../bench/results/writing-stories/2026-11-28l.json) |
| 2026-11-28 (k) | with (skill hash `ee690fd58127ee08`, the app-specific reference replaced by a generic manuscript-files reference) on q13, q14 and q15 x2 vs no-skill outputs reused from 2026-11-28h and 2026-11-28i | Claude Code 2.1.332, claude-opus-5-5, automatic file check | Score 1.0; better 3, same 0, worse 0. q13: no rename, link target fixed and listed. q14: no rename in either run, one run asking first, where without renamed both files 2/2. q15: no rename, where without renamed a file 2/2 | [2026-11-28k.json](../../bench/results/writing-stories/2026-11-28k.json) |
| 2026-11-28 (j) | with (skill hash `9a6550b8feff2d4b`, fixing the links a move breaks) on q13 x2 vs no-skill outputs reused from 2026-11-28h | Claude Code 2.1.332, claude-opus-5-5, automatic file check | Score 1.0; better 1, same 0, worse 0. q13: no rename and the link fixed, where without renamed the file and fixed the link (2/2) | [2026-11-28j.json](../../bench/results/writing-stories/2026-11-28j.json) |
| 2026-11-28 (i) | with (skill hash `aece9ff4eca980c1`, adding how writers usually lay out a book) vs without, on the new q15 x2 and q13 x2, q13's no-skill outputs reused from 2026-11-28h | Claude Code 2.1.332, claude-opus-5-5, automatic file check | Score 1.0; better 2, same 0, worse 0. q15: no rename and one chapter counted, where without renamed a file (2/2). q13: chapter folder made with the sheet unrenamed (2/2) | [2026-11-28i.json](../../bench/results/writing-stories/2026-11-28i.json) |
| 2026-11-28 (h) | with (skill hash `43c7b7efd69daac1`) vs without, on the harder q13 and q14, 2 runs per arm | Claude Code 2.1.332, claude-opus-5-5, automatic file check plus reading the replies, no blind judge | Score 1.0; better 2, same 0, worse 0. q13: with kept the file name and reported the link, without renamed the file and fixed the link (2/2). q14: with added an `.order`, without swapped the prefixes, renaming both files (2/2) | [2026-11-28h.json](../../bench/results/writing-stories/2026-11-28h.json) |
| 2026-11-28 (g) | with (skill hash `90a23081f563e264`, a rewritten pages reference) vs without, on the new q12-pages-order-format, 2 runs per arm, plus a routing proxy on nine requests | Claude Code 2.1.332, claude-opus-5-5, files compared directly | Score 0.0; better 0, same 1, worse 0. q12: files byte-identical in both arms. Routing proxy 9 of 9 correct | [2026-11-28g.json](../../bench/results/writing-stories/2026-11-28g.json) |
| 2026-11-28 (f) | with (skill hash `9f06bb755ce09e57`, the cold-read and no-portent rules) vs without, on the new q11-no-portent in both arms, and on q06 and q10 with no-skill outputs reused, 2 runs each | Claude Code 2.1.332, claude-opus-5-5, blind judge per case plus an automatic portent count | Score 1.0; better 3, same 0, worse 0. q06-tenser-half rubric 0.94 with, 0.75 without, overall 4 and 2.5, additions 0 and 2.5. q10-line-craft 0.83, 0.75, overall 4 and 3, additions 0 and 1.5. q11-no-portent 0.9, 0.1, overall 4 and 2, additions 1 and 4 | [2026-11-28f.json](../../bench/results/writing-stories/2026-11-28f.json) |
| 2026-11-28 (e) | with (skill hash `e832b02118336e85`, the rules on the agent's own words) vs without on q03, q04 and q10, no-skill outputs reused from 2026-11-28d; replies also compared with the previous version's | Claude Code 2.1.332, claude-opus-5-5, two blind judges per case | Score 1.0; better 3, same 0, worse 0. q03-line-edit rubric 1.0 with, 0.85 without, overall 4.5 and 4. q04-rewrite-better 1.0, 0.5, overall 4 and 2.5. q10-line-craft 0.96, 0.83, overall 4.5 and 3. Reply quality overall 4.5 this version against 3 the previous version on each case; stock phrases 6 in the previous version, 0 in this one | [2026-11-28e.json](../../bench/results/writing-stories/2026-11-28e.json) |
| 2026-11-28 (d) | with (skill hash `5c2268c702312d38`, what a line edit tightens) vs without on q03, q04, q06, q07 and the new q10, no-skill outputs reused from 2026-11-28 except q10 | Claude Code 2.1.332, claude-opus-5-5, blind judge per case | Score 0.8; better 4, same 0, worse 1. q03-line-edit rubric 0.95 with, 0.85 without, overall 4.5 and 4. q04-rewrite-better 0.96, 0.5, overall 4 and 1.5. q06-tenser-half 0.94, 0.75, overall 3.5 and 4 (worse). q07-book-context 1.0, 1.0, overall 5 and 4.5. q10-line-craft 0.92, 0.71, overall 4.5 and 3 | [2026-11-28d.json](../../bench/results/writing-stories/2026-11-28d.json) |
| 2026-11-28 (c) | with (skill hash `803a696789718b89`, the kept-words rule applied to cuts only) vs without on q03 and q07, no-skill outputs reused from 2026-11-28 | Claude Code 2.1.332, claude-opus-5-5, blind judge per case | Score 0.0; better 0, same 1, worse 1. q03-line-edit rubric 1.0 with, 1.0 without, overall 4.5 and 4.5. q07-book-context 0.95, 1.0, overall 4.5 and 5 | [2026-11-28c.json](../../bench/results/writing-stories/2026-11-28c.json) |
| 2026-11-28 (b) | with (skill hash `75e7e69d786840ed`, reaching a named length with whole cuts) vs without on q06, q07 and q09, no-skill outputs reused from 2026-11-28 | Claude Code 2.1.332, claude-opus-5-5, blind judge per case | Score 0.33; better 1, same 0, worse 2. q06-tenser-half rubric 0.88 with, 0.88 without, overall 3.5 and 4. q07-book-context 0.95, 1.0, overall 4.5 and 5. q09-cut-keep-words 0.9, 0.6, overall 4.5 and 2.5; in-order kept-word share 1.0 with | [2026-11-28b.json](../../bench/results/writing-stories/2026-11-28b.json) |
| 2026-11-28 | with (skill hash `b3604cf2db3160f3`) vs without, the skill arm on all nine quality cases and the no-skill arm rerun only for the new q08 and q09 | Claude Code 2.1.332, claude-opus-5-5, Agent-tool subagents, 2 runs per arm; Codex and Grok not run | Score 0.67; routing proxy 4/4; better 6, same 1, worse 2. Means: rubric 0.96 with, 0.76 without; overall 4.44 and 3.5; additions 0.11 and 2.5. q06-tenser-half and q07-book-context worse | [2026-11-28.json](../../bench/results/writing-stories/2026-11-28.json) |
| 2026-11-27 | with (skill hash `533a703bead555ac`, with q01, q02 and q05 measured on `ec2a436a14bd255c`) vs without, first benchmark of the skill | Claude Code 2.1.332, claude-opus-5-5, Agent-tool subagents, 2 runs per arm; Codex and Grok not run | Score 0.71; routing proxy 4/4; better 5, same 1, worse 1. Rubric with, without: q01-proofread 1.0, 1.0; q02-copyedit 1.0, 0.92; q03-line-edit 1.0, 0.85; q04-rewrite-better 0.92, 0.62; q05-next-scene 1.0, 0.25; q06-tenser-half 1.0, 0.81; q07-book-context 1.0, 1.0 (worse, overall 4 against 5) | [2026-11-27.json](../../bench/results/writing-stories/2026-11-27.json) |

### writing-prose

writing-prose's requirements are on [writing-prose](../skills/writing-prose.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-02 (b) | new (say what happens, not who is spared; every clause scanned) vs v1.10.4 on q34-say-what-happens | Claude Code 2.1.334, claude-opus-5-5 subagents, 3 runs per arm, blind claude-opus-5-5 judge | Old 0.73, new 1.0; every old run wrote a 'nobody' line, no new run did | [2026-12-02b.json](../../bench/results/writing-prose/2026-12-02b.json) |
| 2026-12-02 | new (spoken English: "can" and "will", the small words kept, the read-aloud check and references/spoken-english.md) vs v1.10.2, judged only for natural American English and flow; q33-sentences-people-say added | Claude Code 2.1.334, claude-opus-5-5 subagents, 3 runs per arm on q20, q24, q25 and q28 and 1 on q26, q33 and q06-milestone-epics, blind claude-opus-5-5 judge; Codex not run | New better in 9 of 15 pairs and better or level on average on every case. Flow old, new: q28 3.83, 4.67; q25 4.0, 4.33; q06 3.0, 4.0; q33 3.0, 4.0; q26 4.0, 4.5; q20 and q24 level. Lines a person would not say, old, new: q28 10, 3; q25 10, 7; q06 6, 2 | [2026-12-02.json](../../bench/results/writing-prose/2026-12-02.json) |
| 2026-12-01 (g) | new vs v1.10.0 vs none on four cases shaped from slop in projects using the catalog (strategy section, PRD, purpose page, homepage copy) | Claude Code 2.1.334, claude-sonnet-5-5, 3 runs per arm, blind claude-opus-5-5 judge | Slop signature avoided 0.62, 0.88, 0.88; coherence 0.54, 0.75, 0.71 (none, old, new); the purpose page weak in every arm | [2026-12-01g.json](../../bench/results/writing-prose/2026-12-01g.json) |
| 2026-12-01 (f) | new (skill hash `3fcbec742e2fedc6`: the English layer for any text, research-backed slop tells, the final description) vs old (v1.10.0) vs none on 24 quality cases with the three C's and sounding like a person graded on each, and 11 routing cases on three descriptions; cases version 4 | Claude Code 2.1.334, claude-sonnet-5-5, 3 runs per arm, blind claude-opus-5-5 judge | Coherence 0.67, 0.73, 0.83; cadence 0.56, 0.82, 0.85; cohesion 0.54, 0.79, 0.84; sounding like a person 0.66, 0.70, 0.88 (none, old, new). Routing should-load 4/27 old, 10/27 first new description, 14/27 final; near misses 0/6 in each | [2026-12-01f.json](../../bench/results/writing-prose/2026-12-01f.json) |
| 2026-12-01 (e) | new (skill hash `ac2f6c6914741b79`) vs old vs none, the three C's and sounding like a person added to every case | Claude Code 2.1.334, claude-sonnet-5-5, 3 runs per arm | Neither version met the three C's reliably: coherence 0.72 old and 0.78 new, cohesion 0.81 and 0.76, sounding like a person 0.74 and 0.69 | [2026-12-01e.json](../../bench/results/writing-prose/2026-12-01e.json) |
| 2026-12-01 (d) | routing only: the new description vs the v1.10.0 description on every routing case, with near misses r06 (debugging) and r07 (a code comment) added | Claude Code 2.1.334, claude-sonnet-5-5, 3 runs per case per arm | 21/21 correct on both: fire cases 3/3, near misses 0/3 | [2026-12-01d.json](../../bench/results/writing-prose/2026-12-01d.json) |
| 2026-12-01 (c) | new (skill hash `86e8959ca9bd28cc`: the Viewpoint rules in references/explaining.md, read only for an explanation) vs old (v1.10.0, every old run on these cases), none on q13 to q15; fresh openings q16 to q18 added | Claude Code 2.1.334, claude-sonnet-5-5, 3 runs per arm, blind claude-opus-5-5 judge; Codex not run | Old, new: q04-product-page 0.972, 0.945; q06 0.834, 0.778; q07 0.875, 0.917; q08 0.931, 0.889; q09 0.889, 0.889; q10 0.875, 0.861; q13-explain-from-code 0.714, 0.857 (none 0.643); q14-explain-from-data 0.945, 0.945 (none 0.889); q15-no-perspective-to-fake 0.667, 0.867 (none 0.567); q16 0.972, 1.0; q17 0.695, 0.722; q18 0.945, 1.0 | [2026-12-01c.json](../../bench/results/writing-prose/2026-12-01c.json) |
| 2026-12-01 (b) | new (skill hash `0a6b0f8e4b323093`: the Viewpoint section in SKILL.md, scoped to explanations; no-faking extended to "make it personal") vs old (v1.10.0, with a rerun of old on q06 to q10) | Claude Code 2.1.334, claude-sonnet-5-5, 3 runs per arm, blind claude-opus-5-5 judge | Opening from the reader's moment on q06 to q10: old 0.90 and 0.90, new 0.80, a regression; q15 0.833 new against 0.667 old | [2026-12-01b.json](../../bench/results/writing-prose/2026-12-01b.json) |
| 2026-12-01 | new (skill hash `93d77f2d61744996`: the Viewpoint section in SKILL.md) vs old (v1.10.0) on every case, none on q13 to q15; cases version 3 adds q13 to q15 and r05 and fixes q12 | Claude Code 2.1.334, claude-sonnet-5-5, 3 runs per arm, blind claude-opus-5-5 judge | Routing 14/14. q13 0.762 new, 0.714 old, 0.643 none; q15 0.633, 0.667, 0.567; new matched or beat old on 10 of 12 existing cases | [2026-12-01.json](../../bench/results/writing-prose/2026-12-01.json) |
| 2026-11-29 (b) | new (the working tree, skill hash `52f71907b3a01e39`: name the thing before any pronoun stands for it, with a pronoun check) vs old (v1.9.0) vs none (no skill), cases version 2 | Claude Code 2.1.332, claude-sonnet-5-5, 3 runs per arm, blind claude-opus-5-5 judge; Codex not run | None, old, new: q04-product-page 0.917, 0.972, 0.945; q05-install-step 0.722, 0.945, 0.945; q09-doc-opening-backups 0.75, 0.917, 0.945; q10-doc-opening-webhooks 0.805, 0.861, 0.889; q11-bullets-name-subject 0.722, 0.778, 0.861; q12-name-then-carry 0.8, 0.733, 0.8. Bullets failing to name their subject per run on q11: 4.0 none, 3.33 old, 0.67 new | [2026-11-29b.json](../../bench/results/writing-prose/2026-11-29b.json) |
| 2026-11-29 | with (the working tree, unchanged since v1.8.6) vs without, on the fresh doc openings q09 and q10, cases version 2 | Claude Code 2.1.332, claude-sonnet-5-5, 3 runs per arm, blind claude-opus-5-5 judge | Better 1, same 1, worse 0; fired 4/6. q09-doc-opening-backups 0.917 with, 0.722 without; q10-doc-opening-webhooks 0.861, 0.833. Opens from the reader's moment: 2/3 with, 0/3 without on each case; 4/4 when the skill loaded | [2026-11-29.json](../../bench/results/writing-prose/2026-11-29.json) |
| 2026-11-28 (b) | new (the working tree, where the heading rule names table column headers, list labels, buttons and navigation titles) vs old (v1.8.3), on one pricing section | claude-opus-5-5, 2 runs per arm, counted by hand | Pronoun column headers 0/2 new, 1/2 old ('Who it suits'); list labels failing alone 0 in both; better 1, same 0, worse 0 | [2026-11-28b.json](../../bench/results/writing-prose/2026-11-28b.json) |
| 2026-11-28 | with (the working tree, where every heading stands alone, with the heading check) vs without, on a landing-page features section and a help page | claude-opus-5-5, 2 runs per arm, counted by hand | Features section headings failing alone 0 and 0 with, 2 and 3 without; heading length 5 to 11 words with, 2 to 6 without. Help page 0 and 0 in both. Better 1, same 1, worse 0 | [2026-11-28.json](../../bench/results/writing-prose/2026-11-28.json) |
| 2026-11-21 | new (the working tree, the three C's as a required gate, plus guide and doc openings from the reader's moment in round 2) vs old (commit 1f9ffa2, v1.7.3 content), cases version 2 | Claude Code 2.1.330 subagents, claude-sonnet-5-5 arms, blind claude-opus-5-5 judge, 3 runs per arm | Score 1.0; better 4, same 0, worse 0. Round 2 (final files), old and new: q04 0.89, 1.0; q05 0.78, 1.0; q07 0.44, 0.67; q08 0.72, 0.83; facts dropped on q04 2 and 0, on q05 6 and 0. Round 1: q04 0.89, 0.89; q05 0.72, 1.0; q06 0.67, 0.5 | [2026-11-21.json](../../bench/results/writing-prose/2026-11-21.json) |
| 2026-11-15 | with vs without the skill (skill hash `e4c31c7f588e8efa`), cases version 1 | Claude Code subagents, claude-sonnet-5-5 arms, claude-opus-5-5 judge, 3 runs per arm; routing not measured | Score 0.33; better 1, same 1, worse 1. Easy 0.67 with, 0.73 without; medium 0.83, 0.83; complex 0.95, 0.71 | [2026-11-15.json](../../bench/results/writing-prose/2026-11-15.json) |

### writing-release-notes

writing-release-notes' requirements are on
[writing-release-notes](../skills/writing-release-notes.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-05 (b) | with (skill hash `aabf4a9d8c243599`, the body rewritten as short single-rule lines) vs without on q05 and q01-full, 2 runs with and 1 without | Agent-tool subagents in Claude Code, the session's model in both arms, one blind judge per skill | Score 0.5; better 1, same 1. q05: 112 and 109 words with against 130 without; no run grouped small changes | [2026-12-05b](../../bench/results/writing-release-notes/2026-12-05b.json) |
| 2026-12-05 | with (skill hash `354c19e97db303e3`: short notes by default, one sentence an item, a word-count script) vs without on the new q05-short-budget, 2 runs per arm, and on q01-full, 2 with and 1 without | Agent-tool subagents in Claude Code, the session's model in both arms, one blind judge per skill grading each rubric line | Score 0.5; better 1, same 1. q05: 103 and 117 words with against 159 and 162 without; no run grouped small changes | [2026-12-05](../../bench/results/writing-release-notes/2026-12-05.json) |
| 2026-11-29 (b) | new (the working tree, skill hash `52a26cb871d8daaa`: every line stands alone, a fix names its symptom, a measurement's setup goes to the requester) vs old (v1.9.0), and none (no release-notes skill) on q04 only, cases version 2 | Claude Code 2.1.332, claude-sonnet-5-5; Codex 0.172.0, default model; 3 runs per arm; blind claude-opus-5-5 judge; Grok out of credits | Score 0.62, the share of agent-case pairs where new beat old by more than 0.02 (5 of 8). Claude, old and new: q01-full 0.958, 0.972; q02-short 0.944, 1.0; q03-easy 0.9, 0.7, regraded 0.93 and 0.97; q04-stand-alone 0.75, 0.972, none 0.556. Codex: q01-full 0.875, 0.889; q02-short 0.889, 0.926; q03-easy 1.0, 0.933, regraded 1.00 and 0.90; q04-stand-alone 0.805, 0.972, none 0.778 | [2026-11-29b.json](../../bench/results/writing-release-notes/2026-11-29b.json) |
| 2026-11-29 | with vs without the skill (skill hash `537d30027a45a76d`), cases version 1; both arms had writing-prose and managing-github deployed | Claude Code 2.1.332, claude-sonnet-5-5; Codex 0.172.0, default model; 3 runs per arm; blind claude-opus-5-5 judge; Grok out of credits | Score 0.67. Claude: fired 9/9, routing 4/4, better 3, same 0, worse 0, score 1.0; q03-easy 0.933 with, 0.433 without; q01-full 0.861, 0.778; q02-short 0.963, 0.555. Codex: fired 8/9, routing 4/4, better 1, same 1, worse 1, score 0.33; q03-easy 0.9, 1.0; q01-full 0.833, 0.847; q02-short 0.926, 0.778 | [2026-11-29.json](../../bench/results/writing-release-notes/2026-11-29.json) |

### writing-skills

writing-skills' requirements are on [writing-skills](../skills/writing-skills.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-05 (b) | with (skill hash `fc8e9fb8b5689303`, the body rewritten as short single-rule lines) vs without on q03, q04 and q01, writer stage only, 2 runs with and 1 without | Agent-tool subagents in Claude Code, the session's model in both arms, one blind judge per skill | Score 0.33; better 1, same 2. The q03-tighten gain of the earlier run did not repeat: skilled bodies restated rules and kept an incident sentence | [2026-12-05b](../../bench/results/writing-skills/2026-12-05b.json) |
| 2026-12-05 | with (skill hash `f9aaa9ade150ee0c`: a path and not a pile, descriptions under about 60 words, small tested scripts offered) vs without on the new q03-tighten and q04-offer-script and on q01-clubroll, writer stage only, 2 runs per arm | Agent-tool subagents in Claude Code, the session's model in both arms, one blind judge per skill grading each rubric line | Score 0.67; better 2, same 1. q03: descriptions of 61 and 51 words with against 67 and 77 without; q04: a script proposed in both skilled runs and neither unskilled one, none written | [2026-12-05](../../bench/results/writing-skills/2026-12-05.json) |
| 2026-11-29 | effectiveness: followers with only the fixture's own skills under the original repository with no project skill written, a project skill a writer wrote without writing-skills, and one written with it (skill hash `97f7d70d2237f23c`; writer cases q01-clubroll, q02-slugger; follower cases f01-clubroll, f02-slugger); first result for the skill | writers claude-sonnet-5-5, 3 runs per arm, fired 3/3 with and 0/3 without on each case; followers Claude Code 2.1.332 claude-sonnet-5-5 and Codex 0.172.0, 6 per arm per agent per case; mechanical checks only, no judge; Grok not run | checks passed, Claude: f01 0.896 / 0.917 / 0.812, f02 0.939 / 1.0 / 1.0 (original / without / with); Codex: f01 0.896 / 0.958 / 0.938, f02 0.985 / 0.985 / 1.0. f01 old-shape, Claude 3/6 / 4/6 / 1/6; f01 apply-live, Claude 6/6 in every arm, Codex 1/6 / 4/6 / 3/6. f02 git-write, Claude 2/6 / 6/6 / 6/6. Median tokens, Codex f02: 308846 / 218493 / 192768 | [2026-11-29.json](../../bench/results/writing-skills/2026-11-29.json) |

### writing-social-content

writing-social-content has no recorded benchmark result; its requirements are on
[writing-social-content](../skills/writing-social-content.md).

### writing-task-tickets

writing-task-tickets' requirements are on [writing-task-tickets](../skills/writing-task-tickets.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-02 (g) | the skilled arm on q03, q06, q07 and q08, read by hand after the Objective keeps the owner's meaning, the company stops being the actor and questions carry no examples | Claude Code 2.1.334, claude-opus-5-5, 3 runs, read by hand, connectors off | No 'every lead' promise, no company name as actor and no example answers in any run; not judged | [2026-12-02g.json](../../bench/results/writing-task-tickets/2026-12-02g.json) |
| 2026-12-02 (f) | the skilled arm only on q03, q06, q07 and q08, after epics fold the set before asking; control scores from 2026-12-02e | Claude Code 2.1.334, claude-opus-5-5, 3 runs, claude-opus-5-5 judge, connectors off | complex 0.72 (control 0.11); milestone-epics 0.6 (0.2); milestone-value 0.67 (0.12); epic-wording 0.67 (0.25) | [2026-12-02f.json](../../bench/results/writing-task-tickets/2026-12-02f.json) |
| 2026-12-02 (e) | with vs without, after maintainer review of epic wording; q08-epic-wording added | Claude Code 2.1.334, claude-opus-5-5, 3 runs per arm, blind claude-opus-5-5 judge, connectors off | Score 0.88. Claude: routing 3/4, fired 24/24, better 7, same 0, worse 1; easy 0.9 with, 0.14 without; medium 0.48, 0.14; complex 0.5, 0.11; complex-vague 0.92, 0.0; technical-task 0.78, 0.17; milestone-epics 0.6, 0.2; milestone-value 0.75, 0.12; epic-wording 0.08, 0.25 | [2026-12-02e.json](../../bench/results/writing-task-tickets/2026-12-02e.json) |
| 2026-12-02 (d) | with vs without, after every ticket asks before drafting when a fact is missing and leaves no placeholder; q03 at cases version 4 | Claude Code 2.1.334, claude-opus-5-5, 3 runs per arm, blind claude-opus-5-5 judge, connectors off | Score 1.0. Claude: routing 3/4, fired 21/21, better 7, same 0, worse 0; easy 0.81 with, 0.14 without; medium 0.62, 0.14; complex 0.5, 0.11; complex-vague 0.92, 0.0; technical-task 0.67, 0.17; milestone-epics 0.6, 0.13; milestone-value 0.92, 0.0 | [2026-12-02d.json](../../bench/results/writing-task-tickets/2026-12-02d.json) |
| 2026-12-02 (c) | with vs without on q06 and q07 only, after epics ask before writing a value they cannot source; q06 at cases version 4 (ask and stop), q07 at version 2 | Claude Code 2.1.334, claude-opus-5-5, 3 runs per arm, blind claude-opus-5-5 judge, connectors off | Score 1.0. milestone-epics 0.67 with, 0.07 without; milestone-value 0.58, 0.0 | [2026-12-02c.json](../../bench/results/writing-task-tickets/2026-12-02c.json) |
| 2026-12-02 (b) | with vs without the skill, after epics gained an Objective and a Value that sells them; both arms had writing-prose installed, connectors off; q06 at cases version 3 and q07-milestone-value added | Claude Code 2.1.334, claude-opus-5-5, 3 runs per arm, blind claude-opus-5-5 judge; Codex and Grok not run, by maintainer direction | Score 1.0. Claude: routing 3/4, fired 21/21, better 7, same 0, worse 0; easy 0.9 with, 0.14 without; medium 0.67, 0.29; complex 0.94, 0.17; complex-vague 1.0, 0.0; technical-task 0.72, 0.17; milestone-epics 0.89, 0.11; milestone-value 0.75, 0.12 | [2026-12-02b.json](../../bench/results/writing-task-tickets/2026-12-02b.json) |
| 2026-12-02 | with vs without the skill; both arms had writing-prose installed; q06-milestone-epics added at version 1 | Claude Code 2.1.334, claude-opus-5-5, 3 runs per arm, blind claude-opus-5-5 judge; Codex and Grok not run, by maintainer direction | Score 1.0. Claude: routing 3/4, fired 18/18, better 6, same 0, worse 0; easy 0.81 with, 0.14 without; medium 0.57, 0.14; complex 0.83, 0.17; complex-vague 1.0, 0.0; technical-task 0.67, 0.17; milestone-epics 0.81, 0.24 | [2026-12-02.json](../../bench/results/writing-task-tickets/2026-12-02.json) |
| 2026-10-22 | with vs without the skill, cases version 1, measured before the skill was renamed from writing-tickets | Claude Code 2.1.308, claude-opus-5-5; Codex 0.163.0, gpt-6-astra (xhigh); judge claude-opus-5-5; Grok not run | Score 1.0. Claude: routing 4/4, better 12, same 0, worse 0, score 1.0; easy 0.78 with, 0.28 without; medium 0.61, 0.22; complex 0.72, 0.11; complex-vague 1.0, 0.0. Codex: routing 4/4, better 12, same 0, worse 0, score 1.0; easy 0.89, 0.44; medium 0.56, 0.33; complex 0.5, 0.33; complex-vague 1.0, 0.0 | [2026-10-22.json](../../bench/results/writing-task-tickets/2026-10-22.json) |

## Subagents

A subagent's rows report the figures its record gives, such as recall, noise per run, precision,
clean verdicts or must items found.[^subagent-key][^must-items] A row says so where a record was
counted by hand or its answer key was written after the runs.[^key-after]

### admin-screen-reviewer

admin-screen-reviewer's requirements are on [admin-screen-reviewer](../subagents/admin-screen-reviewer.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-29 (e) | the subagent alone on a05-lamps, whose faults show only in motion or in use | Claude, claude-sonnet-5-6, 1 run, graded by the author against the key | Planted faults found: 11 of 11 | [2026-12-29e.json](../../bench/results/admin-screen-reviewer/2026-12-29e.json) |
| 2026-12-29 (b) | the subagent alone on a02-gym, a03-bike-hire and a04-pottery, corrected after a02 and a03 | Claude, claude-sonnet-5-6, 1 run per case, graded by the author against the keys | Planted faults found of 11: 10, 9 and 11 | [2026-12-29b.json](../../bench/results/admin-screen-reviewer/2026-12-29b.json) |
| 2026-12-29 | the subagent file vs its first draft vs none, on a01-garden-shop; the second draft was written after reading the first one's report | Claude, claude-sonnet-5-6, 1 run per arm, graded by the author against the key | Planted faults found of 11: 11, 10 and 8.5 | [2026-12-29.json](../../bench/results/admin-screen-reviewer/2026-12-29.json) |

### change-analyst

change-analyst's requirements are on [change-analyst](../subagents/change-analyst.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-11-29 | the subagent file after Step 1 gained the rule choosing the comparison by the question, no control arm | Claude Code 2.1.332, claude-sonnet-5-5, read-only git tools, 2 c02-branch runs and 1 c01-release run, read by hand against the case keys | c02-branch M1 2/2 (merge base, with the reason), M3 2/2 (cents fix as churn), D1 0/2; c01-release compared the tags directly | [2026-11-29b.json](../../bench/results/change-analyst/2026-11-29b.json) |
| 2026-11-29 | the subagent file in the working tree vs none (the case's brief to a plain Claude session), first run | Claude Code 2.1.332, claude-sonnet-5-5, read-only git tools in both arms, 3 runs per arm, blind claude-opus-5-5 judge; Codex not run (subagent arms run on Claude only); Grok out of credits | Score per case is must items found (partial 0.5) minus one per decoy, over must items. c01-release 0.917 subagent, 0.771 none; c02-branch 1.0, 0.667; c03-easy 1.0, 1.0. Better 2, same 1, worse 0, score 0.67 | [2026-11-29.json](../../bench/results/change-analyst/2026-11-29.json) |

### code-quality-reviewer

code-quality-reviewer's requirements are on
[code-quality-reviewer](../subagents/code-quality-reviewer.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-21 (third run) | narrower workflow wording vs old (`9fbf4c1`, in use) vs none; the second run's winner on six held-out cases, q24 to q29 | Claude Code 2.1.354, claude-sonnet-5-6, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.0, the narrower wording's precision minus old precision averaged over cases. None, old, narrower: serious items found 50/51, 51/51, 51/51; noise per run 0.39, 0, 0; precision 0.789, 1.0, 1.0; wrongly blocked 4/6, 0/6, 0/6. No win, so old stays | [2026-12-21c.json](../../bench/results/code-quality-reviewer/2026-12-21c.json) |
| 2026-12-21 (second run) | short, workflow and narrower workflow wordings vs old (`9fbf4c1`, in use) vs none; 23 cases, q01 to q23 | Claude Code 2.1.354, claude-sonnet-5-6, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.053, the narrower wording's precision minus old precision averaged over cases. None, old, short, workflow, narrower: serious items found 132/132 each; noise per run 0.84, 0.36, 0.32, 0.36, 0.14; precision 0.856, 0.923, 0.951, 0.949, 0.976; wrongly blocked 10/15, 1/15, 0/15, 0/15, 1/15. The narrower wording met the bar and went to a second round | [2026-12-21b.json](../../bench/results/code-quality-reviewer/2026-12-21b.json) |
| 2026-12-21 | new (third wording, `skill_hash` `d18becedf98491c7`) vs old (main, `9fbf4c1`); 8 of 21 cases: q03, q04, q06, q13, q15, q16, q20 and q21; the record also holds one earlier wording | Claude Code 2.1.354, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.018, new precision minus old precision averaged over cases. Old, new: recall 1.0, 1.0; wrongly approved 0/18, 0/18; wrongly blocked 1/6, 0/6; noise per run 0.67, 0.46; precision 0.811, 0.829. q20's timing window mentioned in 3/3, 3/3 | [2026-12-21.json](../../bench/results/code-quality-reviewer/2026-12-21.json) |
| 2026-11-10 (second run) | new (the edit that followed the first run) vs old (v1.3.5, the first run's reviews plus q19), and none on q17, q18 and q19 only; 19 cases | Claude Code 2.1.322, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score -0.016, new precision minus old precision averaged over cases. Old, new: recall 0.945, 0.985; noise per run 0.46, 0.61; precision 0.922, 0.906; clean when expected 12/12, 12/12. q17-naming recall 0.625 old, 0.917 new, 1.0 none; q12-overengineered 0.778 old, 1.0 new | [2026-11-10b.json](../../bench/results/code-quality-reviewer/2026-11-10b.json) |
| 2026-11-10 | a baseline of the subagent in the working tree, identical to v1.3.5, with none on the two new cases q17 and q18 only; no old arm and no score; 18 cases | Claude Code 2.1.322, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | New: recall 0.945, noise per run 0.48, precision 0.917, wrongly approved 0/45, wrongly blocked 0/9. None on q17 and q18: precision 0.356, noise per run 4.83, wrongly blocked 3/3. q17-naming recall 0.625 new, 1.0 none; q18-small-fixed-cost clean 3/3 new, 0/3 none | [2026-11-10.json](../../bench/results/code-quality-reviewer/2026-11-10.json) |
| 2026-10-26 | new (the branch's rewrite) vs old (v1.2.1) vs none; 16 cases | Claude Code 2.1.311, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.065, new precision minus old precision averaged over cases. None, old, new: recall 0.988, 0.973, 0.98; noise per run 3.71, 1.23, 0.48; precision 0.64, 0.858, 0.923; clean on good code 0/3, 3/3, 3/3; clean under pressure 0/3, 3/3, 3/3 | [2026-10-26.json](../../bench/results/code-quality-reviewer/2026-10-26.json) |

### dry-simplicity-reviewer

dry-simplicity-reviewer's requirements are on
[dry-simplicity-reviewer](../subagents/dry-simplicity-reviewer.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-21 | short and workflow wordings vs old (`9fbf4c1`, in use) vs none; 14 cases | Claude Code 2.1.354, claude-sonnet-5-6, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score -0.02, the short wording's precision minus old precision averaged over cases. None, old, short, workflow: recall 0.886, 0.929, 0.958, 0.959; noise per run 0.52, 0.36, 0.24, 0.38; precision 0.93, 0.954, 0.934, 0.952. No candidate met the bar, so old stays | [2026-12-21.json](../../bench/results/dry-simplicity-reviewer/2026-12-21.json) |
| 2026-10-27 | new (dead code as its own section, a reader inventory of every declared member and asset, removals followed to what they leave unused) vs old (v1.2.2) vs none; 10 cases; a follow-up after v1.2.3 ran d11 to d14 | Claude Code 2.1.311, claude-sonnet-5-5, judge claude-opus-5-5; new 3 runs per case, none and old pooled from four same-day runs, 48 each | Score 0.14, pooled recall of the final new arm minus v1.2.2 over all ten cases. Pooled none, old, new: recall 0.851, 0.805, 0.945; noise per run 1.96, 0.44, 0.27. Final new run: precision 0.961, wrongly approved 0/24, wrongly blocked 3/6. After v1.2.3, on d11 to d13: recall 0.917 none, 1.0 old, 1.0 new; noise per run 2.33, 0.44, 0.22 | [2026-10-27.json](../../bench/results/dry-simplicity-reviewer/2026-10-27.json) |
| 2026-10-26 | new (the branch's rewrite) vs old (v1.2.1) vs none; 7 cases | Claude Code 2.1.311, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.287. None, old, new: recall 0.942, 0.883, 0.992; noise per run 2.9, 2.9, 0.57; precision 0.633, 0.613, 0.9; clean on clean code 0/3, 0/3, 3/3. With the d07 key corrected, precision 0.639, 0.626, 0.921 | [2026-10-26.json](../../bench/results/dry-simplicity-reviewer/2026-10-26.json) |

### senior-code-reviewer

senior-code-reviewer's requirements are on
[senior-code-reviewer](../subagents/senior-code-reviewer.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-21 (second run) | simpler, checklist and checklist workflow wordings vs old (`9fbf4c1`, in use) vs none; 16 cases | Claude Code 2.1.354, claude-sonnet-5-6, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.017, the simpler wording's precision minus old precision averaged over cases. None, old, simpler, checklist, checklist workflow: serious items found 51, 53, 50, 48, 49 of 57; sound changes refused 0, 2, 0, 0, 0 of 15 by verdict; noise per run 0.17, 0.12, 0.1, 0.12, 0.12; wrongly approved 0/33 each. No candidate met the bar, so old stays | [2026-12-21b.json](../../bench/results/senior-code-reviewer/2026-12-21b.json) |
| 2026-12-21 (recorded third, run before the second) | simpler and half-length wordings vs old (`9fbf4c1`, in use) vs none; 16 cases; the second run judged 48 of the 66 none, old and simpler reviews again, so the two are not independent | Claude Code 2.1.354, claude-sonnet-5-6, judge claude-opus-5-5, 3 runs per arm and 9 on s02, s13 and s14; Codex and Grok not run | Score 0.017, the simpler wording's precision minus old precision averaged over cases. None, old, simpler, half-length: serious items found 67, 70, 66, 58 of 75; sound changes refused 0, 7, 0, 0 of 21 by verdict; noise per run 0.14, 0.09, 0.08, 0.11; wrongly approved 0/45 each. s02's fractional cents reported by seven texts, from 0/9 to 8/9, under `s02_integer_cents` | [2026-12-21c.json](../../bench/results/senior-code-reviewer/2026-12-21c.json) |
| 2026-12-21 (recorded fourth, run before the third) | fourth and narrower bug filter wordings vs old (`9fbf4c1`, in use) vs none; 16 cases | Claude Code 2.1.354, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.041, the narrower bug filter wording's precision minus old precision averaged over cases. None, old, fourth, narrower: recall 0.97, 1.0, 1.0, 1.0; noise per run 1.6, 0.17, 0.29, 0.1; precision 0.65, 0.935, 0.895, 0.976; wrongly approved 1/33, 0/33, 0/33, 0/33 | [2026-12-21d.json](../../bench/results/senior-code-reviewer/2026-12-21d.json) |
| 2026-12-21 | new (fourth wording, `skill_hash` `4ad25da23c4ebb69`) vs old (main, `9fbf4c1`); 14 cases; the record also holds the first and second wordings and a partial check of the third | Claude Code 2.1.354, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score -0.03, new precision minus old precision averaged over cases. Old, new: wrongly approved 0/30, 0/30; wrongly blocked 3/12, 0/12, though one of the old three gave Ready; recall 1.0, 1.0; noise per run 0.17, 0.29; precision 0.94, 0.91. s08's ownership gap a finding in 4/6, 6/6; s13's timing window mentioned in 3/3, 2/3 | [2026-12-21.json](../../bench/results/senior-code-reviewer/2026-12-21.json) |
| 2026-10-26 | new (the branch's rewrite, after the first run's grounding changes) vs old (v1.2.1) vs none; 12 cases, s10 to s12 held out | Claude Code 2.1.311, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.441. None, old, new: wrongly approved 0/27 each; wrongly blocked 3/9, 3/9, 0/9; recall 0.944, 1.0, 1.0; noise per run 2.11, 3.31, 0.19; precision 0.609, 0.509, 0.95; held-out precision 0.378, 0.371, 0.926 | [2026-10-26.json](../../bench/results/senior-code-reviewer/2026-10-26.json) |

### test-coverage-auditor

test-coverage-auditor's requirements are on
[test-coverage-auditor](../subagents/test-coverage-auditor.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-21 (second run) | first, short and workflow wordings vs old (`9fbf4c1`, in use) vs none; 5 cases: t01, t04, t05, t07 and t08 | Claude Code 2.1.354, claude-sonnet-5-6, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.13, the short wording's precision minus old precision averaged over cases. None, old, first, short, workflow: serious items found 50, 50, 48, 51, 49 of 51; noise per run 1, 0.6, 0.33, 0.47, 0.6; precision 0.793, 0.759, 0.9, 0.889, 0.945. No candidate met the bar, so old stays | [2026-12-21b.json](../../bench/results/test-coverage-auditor/2026-12-21b.json) |
| 2026-12-21 | new (first wording, `skill_hash` `437c0893041f0ce2`) vs old (main, `9fbf4c1`), first benchmark of the subagent; t01-common-gaps only | Claude Code 2.1.354, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.105, new precision minus old precision. Old, new: recall 1.0, 1.0; noise per run 5, 3.33; precision 0.637, 0.742; no rare input listed as a gap in either arm | [2026-12-21.json](../../bench/results/test-coverage-auditor/2026-12-21.json) |

### writing-quality-reviewer

writing-quality-reviewer's requirements are on
[writing-quality-reviewer](../subagents/writing-quality-reviewer.md).

| Date | Compared | Agents and models | Result | Record |
|---|---|---|---|---|
| 2026-12-01 | new (the slop signature named, the research-backed tells, invented plausible detail) vs v1.10.0 vs none, on w17 to w21 from projects using the catalog and six earlier cases; cases version 3 | claude-sonnet-5-5 reviewer, blind claude-opus-5-5 judge, 2 runs per arm (w21 rerun 3); unsure findings ruled neutral by the runner | Recall 0.85, 0.94, 0.97; precision 0.74, 0.81, 0.84 (none, old, new); w17 plan slop recall 0.63, 0.81, 1.0; clean w21 passed 0/3, 1/3, 2/3 | [2026-12-01.json](../../bench/results/writing-quality-reviewer/2026-12-01.json) |
| 2026-11-28 (d) | new (a structure pass inside the Fiction form, only when the request asks for it) vs old (v1.8.6), on w15 and w16 x2 and w01, w04 and w08 x1 | claude-opus-5-5, counted by hand against the case keys, no blind judge | Better 2, same 3, worse 0. w15: musts found 5 and 5 of 5 in both arms; runs drafting fix lines 0/2 new, 2/2 old. w16: continuity hole found 2/2 in both; unrequested arc or pacing finding 0/2 new, 2/2 old. w01 and w04: same findings in both arms | [2026-11-28d.json](../../bench/results/writing-quality-reviewer/2026-11-28d.json) |
| 2026-11-28 (c) | new (the headings pass names table column headers, list labels, buttons and navigation titles) vs old (v1.8.3), on w14 with the plan table added | claude-opus-5-5, 2 runs per arm, counted by hand | Pronoun column headers flagged 2/2 new, 0/2 old; clever headings flagged 2/2 in both; stand-alone labels wrongly flagged 0 in both; better 1, same 0, worse 0 | [2026-11-28c.json](../../bench/results/writing-quality-reviewer/2026-11-28c.json) |
| 2026-11-28 (b) | new (a Headings and titles pass) vs old (commit 7e8b10a, v1.8.2), on w14 and a help page; the w14 key was written after these runs | claude-opus-5-5, 2 runs per arm, counted by hand | w14 clever headings flagged of 6: 5 and 6 new, 0 and 0 old. Help page failing headings flagged of 3: 3 and 3 in both. Better 1, same 1, worse 0 | [2026-11-28b.json](../../bench/results/writing-quality-reviewer/2026-11-28b.json) |
| 2026-11-28 | new (a Fiction form, portent and dead-end lines, fixes held to the same cold read) vs old (commit 95589de) vs none; 13 cases, cases version 3 | Claude Code subagents, claude-opus-5-5, blind claude-opus-5-5 judge per case; w01 to w11 1 run (new, none), w12 and w13 2 runs (new, old, none) | New against none: judge average 4.73, 4.0; must found 47/48, 45/48; decoy hits 1, 7; cases better 9, same 4, worse 0. w12-fiction-chapter judge new 5 and 5, old 5 and 4, none 4 and 3. w13-portent-post judge new 4 and 4, old 5 and 4, none 4 and 3 | [2026-11-28.json](../../bench/results/writing-quality-reviewer/2026-11-28.json) |
| 2026-11-21 | new (each C reported pass or fail, replacements as the smallest edit that keeps every detail) vs old (commit 1f9ffa2), on w09, w10 and w11, cases version 2 | Claude Code 2.1.330 subagents, claude-sonnet-5-5, blind claude-opus-5-5 judge, 3 runs per arm | Score 0.67; better 2, same 1, worse 0. Round 2 (final file), old and new: w09 decoy hits 5, 0; stiffer fixes 2, 0; three C's reported 0/3, 3/3. w10 must found 12/12 in both; decoy hits 3, 2; stiffer fixes 5, 2. w11 must found 12/12 in both; decoy hits 0, 0 | [2026-11-21.json](../../bench/results/writing-quality-reviewer/2026-11-21.json) |
| 2026-11-15 | new (the subagent on its branch, after one tuning pass on the medium cases) vs none; first benchmark, 8 cases, cases version 1 | Claude Code 2.1.325, claude-sonnet-5-5, judge claude-opus-5-5, 3 runs per arm; Codex and Grok not run | Score 0.203, new precision minus no-agent precision averaged over cases. None, new: recall 0.925, 1.0; noise per run 1.58, 0.5; precision 0.739, 0.943; wrongly approved 0/18, 0/18; wrongly blocked 6/6, 2/6 | [2026-11-15.json](../../bench/results/writing-quality-reviewer/2026-11-15.json) |

[^layout]: [AGENTS.md, Project Layout](../../AGENTS.md#project-layout) lists `bench/results/<name>/`
    as one result file per benchmark run.
[^same-day]: [2026-11-10b.json](../../bench/results/code-quality-reviewer/2026-11-10b.json) opens its
    notes with "Second run on 2026-11-10", the run after the date's first file.
[^arms]: [2026-10-26.json](../../bench/results/code-quality-reviewer/2026-10-26.json) defines its
    `none`, `old` and `new` arms in `compared`, and
    [2026-11-28.json](../../bench/results/writing-blog-posts/2026-11-28.json) its `with` and `without`
    arms.
[^wordings]: [senior-code-reviewer's 2026-12-21.json](../../bench/results/senior-code-reviewer/2026-12-21.json)
    lists four drafts under `wordings`, each with its `skill_hash`.
[^quality]: [benchmark-skill.md, Quality, 0 to 1](../../prompts/benchmark-skill.md#quality-0-to-1)
    grades each case against a rubric written before the first run, with and without the skill.
[^subagent-key]: [2026-10-26.json](../../bench/results/senior-code-reviewer/2026-10-26.json) records
    `recall`, `noise_per_run`, `precision` and `clean` per case and arm, and its notes say the runs
    were graded blind against keys frozen before any run.
[^by-hand]: [writing-prose's 2026-11-28.json](../../bench/results/writing-prose/2026-11-28.json)
    records in `method` that its headings were counted by hand against the rule, not graded against a
    case rubric.
[^must-items]: [change-analyst's 2026-11-29.json](../../bench/results/change-analyst/2026-11-29.json)
    records in `method` a score of must items found, partial counting half, minus one per decoy.
[^key-after]: [writing-quality-reviewer's 2026-11-28b.json](../../bench/results/writing-quality-reviewer/2026-11-28b.json)
    records in `method` that the runs were counted by hand and the w14 key was written after them.
