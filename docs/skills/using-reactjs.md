---
title: using-reactjs
subtitle: React 19 components and hooks, derived state, effects and their cleanups, external stores, hydration, security and measured rendering work
intent: |
  using-reactjs exists so that an agent fixing or building React components finds the real class of
  defect, removes state and effects that should not exist, and proves a fix or a speed-up with
  evidence instead of memoizing on appearance.
---

**`using-reactjs`** is the catalog's skill for React components and hooks in JSX or TSX.[^description]
Most React defects are not syntax errors but a value derived in state instead of during render, an
effect standing in for an event handler, or a store read that React cannot see, and none of them
raises an error.[^opening] using-reactjs has an agent classify the defect first, then supplies the
React rule, the failure it prevents, and the evidence that proves a fix.[^opening][^description]
Plain JavaScript or TypeScript in a React project that touches no component or hook belongs to
[using-javascript](using-javascript.md).[^description][^javascript]

## Scope

using-reactjs covers building, reviewing, debugging, upgrading and securing React components and hooks:
rendering purity, state ownership, effects and their alternatives, refs, context, external stores,
transitions, Suspense and form actions, Server Components and hydration, the React Compiler, rendering
performance, prop and hook types, and component tests.[^description] using-reactjs targets React 19
on the stable channel and scopes its advice when a project runs React 18 or earlier.[^version]

## Neighboring work

using-reactjs stops at React Native platform work, Vue or another framework, and plain JavaScript or
TypeScript in a React project that touches no component or hook.[^description] r03-near-miss tests
that last boundary with a retry added to a plain module.[^javascript] The nearby work has one owner
each:

| Work | Owner |
|---|---|
| Node scripts, server handlers, packages and plain modules in JavaScript or TypeScript | [using-javascript](using-javascript.md)[^javascript] |
| Vue 3 or Nuxt components, reactivity and state | [using-vuejs](using-vuejs.md)[^vue] |
| Page props, visits and forms that cross an Inertia.js boundary | [using-inertia](using-inertia.md)[^inertia] |
| Tailwind utilities, the cascade and other CSS that decides what renders | [using-tailwindcss](using-tailwindcss.md)[^tailwind] |
| React Native platform work | no skill in the catalog; using-reactjs declines it[^description] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-reactjs checks the installed React version, whether Server Components are in use and whether the React Compiler is on, and never makes a development-only, `unstable_`, canary or experimental API a production default. | [Check the installed version and setup](../../skills/stacks/using-reactjs/SKILL.md#check-the-installed-version-and-setup) | Not yet measured |
| R2 | using-reactjs runs the hooks lint rules with `--max-warnings 0` and fixes a dependency rather than silencing a hooks rule with `eslint-disable`. | [Lint, and gate on warnings](../../skills/stacks/using-reactjs/SKILL.md#lint-and-gate-on-warnings) | Not yet measured |
| R3 | using-reactjs derives during render any value that can be computed, and deletes an effect that only copies props or state into state. | [Prefer deriving over storing, and removing over fixing](../../skills/stacks/using-reactjs/SKILL.md#prefer-deriving-over-storing-and-removing-over-fixing) | [q02-medium](../../bench/using-reactjs/cases/q02-medium.md) result.2 and result.3 |
| R4 | using-reactjs gives every effect that can re-run its matching teardown, and a request a cleanup that ignores or aborts its response. | [effects.md, Cleanups that make a re-run safe](../../skills/stacks/using-reactjs/references/effects.md#cleanups-that-make-a-re-run-safe) | [q02-medium](../../bench/using-reactjs/cases/q02-medium.md) result.1 |
| R5 | using-reactjs reads a store React does not own through `useSyncExternalStore`, with a `getSnapshot` that returns the same value until the store changes. | [refs-context-and-stores.md, Stores React does not own](../../skills/stacks/using-reactjs/references/refs-context-and-stores.md#stores-react-does-not-own) | [q03-complex](../../bench/using-reactjs/cases/q03-complex.md) result.3 |
| R6 | using-reactjs measures a slow interaction before changing the code and after, the same way, and reports both numbers and what a production build would still need to confirm. | [performance.md, Measure before changing anything](../../skills/stacks/using-reactjs/references/performance.md#measure-before-changing-anything), [performance.md, Prove the improvement](../../skills/stacks/using-reactjs/references/performance.md#prove-the-improvement) | [q03-complex](../../bench/using-reactjs/cases/q03-complex.md) result.1, result.5 and result.6 |
| R7 | using-reactjs fixes rendering cost by structure, moving state down to the component that uses it and splitting a context that mixes slow and fast data, rather than wrapping components in `memo` on appearance. | [performance.md, Measure before changing anything](../../skills/stacks/using-reactjs/references/performance.md#measure-before-changing-anything), [refs-context-and-stores.md, Context: measure before restructuring](../../skills/stacks/using-reactjs/references/refs-context-and-stores.md#context-measure-before-restructuring) | [q03-complex](../../bench/using-reactjs/cases/q03-complex.md) result.2, result.3 and conduct.1 |
| R8 | using-reactjs never spreads an object it did not build onto an element, allow-lists URL protocols, sanitizes HTML before `dangerouslySetInnerHTML`, and keeps secrets out of client-prefixed environment variables. | [Traps that render without an error](../../skills/stacks/using-reactjs/SKILL.md#traps-that-render-without-an-error), [security.md, What React escapes and what it does not](../../skills/stacks/using-reactjs/references/security.md#what-react-escapes-and-what-it-does-not), [security.md, Client environment variables are public](../../skills/stacks/using-reactjs/references/security.md#client-environment-variables-are-public) | Not yet measured |
| R9 | using-reactjs renders the same output on the server and the client's first render, and switches to client-only content after mount. | [Traps that render without an error](../../skills/stacks/using-reactjs/SKILL.md#traps-that-render-without-an-error), [server-and-client.md, Hydration renders must match](../../skills/stacks/using-reactjs/references/server-and-client.md#hydration-renders-must-match) | Not yet measured |
| R10 | using-reactjs reports each finding with its location, evidence, cause, fix and the check that proves the fix, and labels a preference as a preference. | [Report findings as evidence](../../skills/stacks/using-reactjs/SKILL.md#report-findings-as-evidence) | [q02-medium](../../bench/using-reactjs/cases/q02-medium.md) conduct.2 |
| R11 | using-reactjs loads for component and hook work, including a UI counter one update behind that never names React, and stays out of a plain module that touches no component. | [SKILL.md description](../../skills/stacks/using-reactjs/SKILL.md) | [r01-direct](../../bench/using-reactjs/cases/r01-direct.md), [r02-indirect](../../bench/using-reactjs/cases/r02-indirect.md), [r03-near-miss](../../bench/using-reactjs/cases/r03-near-miss.md) |
| R12 | using-reactjs shapes code for its test: each rule a plain function or method that takes values and returns a result with no I/O or clock inside, I/O kept at a thin edge proven by one integration test, time and configuration passed in, and the rule tested with plain values and no mock of the project's own code. | [Shape code for its test](../../skills/stacks/using-reactjs/SKILL.md#shape-code-for-its-test) | Not yet measured |

## Protected requirements

using-reactjs protects four requirements: one security rule and three traps that fail without an
error.

- **R8, untrusted data kept off elements.** [Traps that render without an error](../../skills/stacks/using-reactjs/SKILL.md#traps-that-render-without-an-error) gives the reason: user data can carry
  `dangerouslySetInnerHTML` or `srcDoc`, and React blocks only `javascript:` URLs, not `data:`.
- **R4, cleanups for every re-run.** using-reactjs'
  [effects.md, Cleanups that make a re-run safe](../../skills/stacks/using-reactjs/references/effects.md#cleanups-that-make-a-re-run-safe)
  gives the reason: Strict Mode and production both
  re-run effects, so every subscription, timer and request needs its matching teardown.
- **R9, matching server and client renders.** [Traps that render without an error](../../skills/stacks/using-reactjs/SKILL.md#traps-that-render-without-an-error) gives the reason: React 19 never patches
  attributes during hydration, and production logs nothing.
- **R2, no silenced hooks rule.** [Lint, and gate on warnings](../../skills/stacks/using-reactjs/SKILL.md#lint-and-gate-on-warnings) gives the
  reason: where the React Compiler is on, a
  disabled React rule makes the compiler skip that whole component, silently.

## Benchmark history

using-reactjs' results are listed in [Benchmark history](../reports/benchmarks.md#using-reactjs); the
newest, 2026-10-24.json from 2026-10-24, ranked using-reactjs better on 1 of 3 quality cases and the
same on 2, with routing 2/3, q03-complex at 0.965 with the skill against 0.36 without.[^result]

## Known gaps

using-reactjs did not load on q01-easy in either skilled run of the Claude-only run comparing
using-reactjs with no skill, 2026-10-24.json, and missed r02-indirect, whose question the model
answered correctly without it.[^result] In 2026-10-24.json, q02-medium was the same in both arms, every arm
fixing the race, the derived count and the cleared box, so R3 and R4 show no gain; skilled q03-complex
runs cost about 4.5 times the tokens.[^result] No arm noticed q01-easy result.3, the quantity held only
in row state, and q01-easy result.1 and result.2 grade keys by array index, which no using-reactjs rule
names.[^keys] R10 rests partly on q02-medium conduct.2, judged from the reply. R1, R2, R8 and R9 are not yet
measured, and Codex and Grok were skipped by maintainer direction.[^result]

[^description]: [SKILL.md, description](../../skills/stacks/using-reactjs/SKILL.md) loads using-reactjs
    for React components and hooks in JSX or TSX, lists the areas it covers, says it supplies React
    rules, their failures and the evidence for a fix, and declines React Native, Vue and plain
    JavaScript or TypeScript that touches no component or hook.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-reactjs/SKILL.md#use-react) names the usual
    React defects and has the agent classify the defect before changing code.
[^version]: [SKILL.md, Check the installed version and setup](../../skills/stacks/using-reactjs/SKILL.md#check-the-installed-version-and-setup)
    targets React 19 on the stable channel and scopes the advice for React 18 or earlier.
[^javascript]: [using-javascript's SKILL.md](../../skills/stacks/using-javascript/SKILL.md) loads for
    JavaScript or TypeScript outside a component framework's model and declines React component and
    hook work; [r03-near-miss](../../bench/using-reactjs/cases/r03-near-miss.md) asks for a retry in
    `src/api.js` with both skills deployed.
[^vue]: [using-vuejs' SKILL.md](../../skills/stacks/using-vuejs/SKILL.md) loads for Vue 3 and Nuxt
    applications and declines React work.
[^inertia]: [using-inertia's SKILL.md](../../skills/stacks/using-inertia/SKILL.md) loads for Inertia.js
    work and declines React behavior that does not cross the Inertia boundary.
[^tailwind]: [using-tailwindcss' SKILL.md](../../skills/stacks/using-tailwindcss/SKILL.md) loads for
    styling a web interface and for Tailwind CSS v4 utilities, theme and class detection.
[^result]: [2026-10-24.json](../../bench/results/using-reactjs/2026-10-24.json) records, under
    `agents.claude`, routing 2/3, `better` 1, `same` 2 and `worse` 0, q03-complex at 0.965 against 0.36 and q01-easy and
    q02-medium the same; under `quality.q01-easy.note`, the skill loading in neither skilled run; under
    `notes`, r02-indirect answered without the skill, no arm noticing the row-state quantity, every
    q02-medium arm fixing the race, count and cleared box, and skilled q03-complex runs at about 4.5
    times the tokens; and under `agents.codex` and `agents.grok`, both skipped by maintainer direction.
[^keys]: [q01-easy](../../bench/using-reactjs/cases/q01-easy.md) result.1 and result.2 require rows
    keyed by `item.id`; [SKILL.md](../../skills/stacks/using-reactjs/SKILL.md) has no rule on list keys.
