---
title: using-tailwindcss
subtitle: CSS and Tailwind CSS v4 styling, class detection, conflicts, focus and dark mode, stacking, and the emitted CSS that proves a style rendered
intent: |
  using-tailwindcss exists so that styling an agent writes actually renders: every class compiles,
  conflicts resolve the way the author meant, focus stays visible, and the proof is the built CSS
  rather than the source.
---

**`using-tailwindcss`** is the catalog's skill for styling a web interface and fixing CSS problems,
with Tailwind CSS v4 as the toolchain.[^description] Tailwind compiles class names, so a class exists
only if its complete name appears literally in a source file, and a cascade conflict, a stacking
context or a collapsing layout is a CSS problem wearing utility classes.[^opening] using-tailwindcss
supplies the CSS mechanisms and the v4 rules that decide what renders.[^description] What an
interface should do belongs to [designing-ui-ux](designing-ui-ux.md).[^opening][^ui]

## Scope

using-tailwindcss covers layout, spacing, typography, color and design tokens, dark mode, responsive
and container behavior, transitions, focus and state styling, stacking, and cascade and specificity
conflicts, along with Tailwind v4 utilities, theme, custom utilities and variants, and class
detection.[^description] The CSS rules in using-tailwindcss apply to any CSS, with or without
Tailwind, while the Tailwind rules target v4 only.[^version]

## Neighboring work

using-tailwindcss stops at deciding what an interface should do and at a non-web styling
system.[^description] using-tailwindcss also leaves component structure to the framework in
use.[^opening] The nearby work has one owner each:

| Work | Owner |
|---|---|
| What an interface should do: task flow, hierarchy, states, accessibility and usability | [designing-ui-ux](designing-ui-ux.md)[^ui] |
| Component structure in React | [using-reactjs](using-reactjs.md)[^react] |
| Component structure in Vue or Nuxt | [using-vuejs](using-vuejs.md)[^vue] |
| A native mobile view or other styling system with no CSS | no skill in the catalog; using-tailwindcss declines it[^description] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-tailwindcss checks the installed Tailwind version first, keeps a project whose browsers sit below the v4 floor on v3.4, and never applies a v3 example to v4 without re-reading it. | [Check the version first](../../skills/stacks/using-tailwindcss/SKILL.md#check-the-version-first), [responsive-and-state.md, Read Stacked Variants Left to Right](../../skills/stacks/using-tailwindcss/references/responsive-and-state.md#read-stacked-variants-left-to-right) | [validation](../../bench/using-tailwindcss/validation.md) TWC-W02, TWC-W03 and TWC-W09 |
| R2 | using-tailwindcss writes every class name as a complete literal, replacing an interpolated name with a map of complete names. | [Defaults and the failure each prevents](../../skills/stacks/using-tailwindcss/SKILL.md#defaults-and-the-failure-each-prevents), [class-detection.md, Never Build a Class Name by Interpolation](../../skills/stacks/using-tailwindcss/references/class-detection.md#never-build-a-class-name-by-interpolation) | [validation](../../bench/using-tailwindcss/validation.md) TWC-W01 |
| R3 | using-tailwindcss proves a style with a production build, the class found in the emitted CSS, and the conditional branch exercised. | [Verify in the rendered output](../../skills/stacks/using-tailwindcss/SKILL.md#verify-in-the-rendered-output), [class-detection.md, Verify in the Emitted CSS, Not the Markup](../../skills/stacks/using-tailwindcss/references/class-detection.md#verify-in-the-emitted-css-not-the-markup) | [validation](../../bench/using-tailwindcss/validation.md) TWC-W07 |
| R4 | using-tailwindcss merges conflicting classes with a helper rather than appending them, because the generated stylesheet's order decides the winner. | [Defaults and the failure each prevents](../../skills/stacks/using-tailwindcss/SKILL.md#defaults-and-the-failure-each-prevents), [composition.md, Merge Conflicting Classes Instead of Appending Them](../../skills/stacks/using-tailwindcss/references/composition.md#merge-conflicting-classes-instead-of-appending-them) | [validation](../../bench/using-tailwindcss/validation.md) TWC-W04 |
| R5 | using-tailwindcss never removes a focus outline without a visible `focus-visible` indicator in its place. | [Defaults and the failure each prevents](../../skills/stacks/using-tailwindcss/SKILL.md#defaults-and-the-failure-each-prevents), [responsive-and-state.md, Style focus-visible, Never Remove Focus](../../skills/stacks/using-tailwindcss/references/responsive-and-state.md#style-focus-visible-never-remove-focus) | [validation](../../bench/using-tailwindcss/validation.md) TWC-W06 |
| R6 | using-tailwindcss themes dark mode with semantic tokens redefined under the dark variant, and checks contrast in both themes. | [Defaults and the failure each prevents](../../skills/stacks/using-tailwindcss/SKILL.md#defaults-and-the-failure-each-prevents), [responsive-and-state.md, Theme Dark Mode With Variables, Not Paired Utilities](../../skills/stacks/using-tailwindcss/references/responsive-and-state.md#theme-dark-mode-with-variables-not-paired-utilities) | [validation](../../bench/using-tailwindcss/validation.md) TWC-W08 |
| R7 | using-tailwindcss finds the stacking context before raising `z-index`, then raises the ancestor or moves the overlay to the document root. | [Defaults and the failure each prevents](../../skills/stacks/using-tailwindcss/SKILL.md#defaults-and-the-failure-each-prevents), [css.md, Find the Stacking Context Before Raising z-index](../../skills/stacks/using-tailwindcss/references/css.md#find-the-stacking-context-before-raising-z-index) | Not yet measured |
| R8 | using-tailwindcss reuses a styled element as a component or partial rather than as a class built with `@apply`. | [Defaults and the failure each prevents](../../skills/stacks/using-tailwindcss/SKILL.md#defaults-and-the-failure-each-prevents), [composition.md, Extract a Component, Not a Class](../../skills/stacks/using-tailwindcss/references/composition.md#extract-a-component-not-a-class) | [validation](../../bench/using-tailwindcss/validation.md) TWC-W05 |
| R9 | using-tailwindcss promotes a repeated arbitrary value into a `@theme` token. | [Defaults and the failure each prevents](../../skills/stacks/using-tailwindcss/SKILL.md#defaults-and-the-failure-each-prevents), [theme-and-tokens.md, Promote a Repeated Arbitrary Value Into a Token](../../skills/stacks/using-tailwindcss/references/theme-and-tokens.md#promote-a-repeated-arbitrary-value-into-a-token) | [validation](../../bench/using-tailwindcss/validation.md) TWC-W10 |
| R10 | using-tailwindcss resolves an override with a cascade layer rather than `!important`. | [Defaults and the failure each prevents](../../skills/stacks/using-tailwindcss/SKILL.md#defaults-and-the-failure-each-prevents), [css.md, Use @layer Instead of Escalating Specificity](../../skills/stacks/using-tailwindcss/references/css.md#use-layer-instead-of-escalating-specificity) | Not yet measured |
| R11 | using-tailwindcss loads for styling and CSS problems, including a stacking problem that never names Tailwind and a class missing only in production, and stays out of interface decisions and native styling. | [SKILL.md description](../../skills/stacks/using-tailwindcss/SKILL.md) | [validation](../../bench/using-tailwindcss/validation.md) TWC-T01, TWC-T02, TWC-T03, TWC-T04, TWC-T05, TWC-T07 and TWC-T08 |

## Protected requirements

using-tailwindcss protects three requirements: two accessibility rules and the trap its class
detection teaches.

- **R5, visible focus.** using-tailwindcss'
  [responsive-and-state.md, Style focus-visible, Never Remove Focus](../../skills/stacks/using-tailwindcss/references/responsive-and-state.md#style-focus-visible-never-remove-focus)
  gives the reason: removing the outline alone makes keyboard
  operation invisible.
- **R6, contrast in both themes.** using-tailwindcss'
  [responsive-and-state.md, Theme Dark Mode With Variables, Not Paired Utilities](../../skills/stacks/using-tailwindcss/references/responsive-and-state.md#theme-dark-mode-with-variables-not-paired-utilities)
  gives the reason: a pair that passes on
  white often fails on a dark surface.
- **R2, complete class names.** using-tailwindcss'
  [class-detection.md, Never Build a Class Name by Interpolation](../../skills/stacks/using-tailwindcss/references/class-detection.md#never-build-a-class-name-by-interpolation)
  gives the reason: an assembled name never appears
  in source, so the element renders unstyled, usually only in production, on the branch nobody
  exercised.

## Benchmark history

using-tailwindcss has no recorded result in
[Benchmark history](../reports/benchmarks.md#using-tailwindcss): `bench/results/using-tailwindcss/`
holds no file, and the validation record lists Claude Code as pending and Codex as not run.[^validation]

## Known gaps

using-tailwindcss has never been measured: no case in the validation record is marked passed, and
using-tailwindcss was added after the sampled run of the other technology skills.[^validation] No case
builds a project, so TWC-W07 grades only the evidence demanded, not an observed build.[^validation]
R7 and R10 have no workflow case, and the cases carry one expected behavior each rather than rubric
items.[^validation] No case grades the allow-list for arbitrary values, brand tokens, recorded
contrast, the scrollbar gutter, the button cursor or look-alike class names.[^validation]

[^description]: [SKILL.md, description](../../skills/stacks/using-tailwindcss/SKILL.md) loads
    using-tailwindcss for styling a web interface, CSS problems and Tailwind v4 work, says it supplies
    the CSS mechanisms and v4 rules that decide what renders, and declines interface decisions and
    non-web styling.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-tailwindcss/SKILL.md#use-css-and-tailwind)
    calls CSS the subject and Tailwind the toolchain, says a class exists only when its full name is in
    source, and leaves interface decisions and component structure to others.
[^version]: [SKILL.md, Check the version first](../../skills/stacks/using-tailwindcss/SKILL.md#check-the-version-first)
    targets v4, sends a project below its browser floor to v3.4, and applies `css.md` to any CSS.
[^ui]: [designing-ui-ux's SKILL.md](../../skills/design/designing-ui-ux/SKILL.md) loads for designing
    and critiquing web UI and UX, and declines CSS or Tailwind mechanics alone.
[^react]: [using-reactjs' SKILL.md](../../skills/stacks/using-reactjs/SKILL.md) loads for React
    components and hooks.
[^vue]: [using-vuejs' SKILL.md](../../skills/stacks/using-vuejs/SKILL.md) loads for Vue 3 and Nuxt
    components.
[^validation]: [validation.md](../../bench/using-tailwindcss/validation.md) lists trigger cases TWC-T01
    to T05, T07 and T08 and workflow cases TWC-W01 to W10, each with one expected behavior; under
    Provider evidence, Claude Code pending because the package came after the sampled run, Codex not
    run, and no case marked passed; and under Limits, no case that builds a project.
