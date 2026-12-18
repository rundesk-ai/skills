---
title: using-vuejs
subtitle: Vue 3 and Nuxt components, reactive connections, watchers and their cleanup, request-local SSR state, Nuxt fetching and behavior-level tests
intent: |
  using-vuejs exists so that Vue and Nuxt code an agent writes or fixes keeps clear state ownership,
  reactive dependencies that stay connected, and effects that clean up after themselves, proved by
  what renders and what the component emits.
---

**`using-vuejs`** is the catalog's skill for Vue 3 and Nuxt applications.[^description] using-vuejs has
an agent make state ownership, reactive dependencies and effect lifetimes explicit, because each of
those fails quietly: a destructured store stops updating, a watcher reads a value once, an
uncancelled request writes stale data.[^opening][^defaults] using-vuejs supplies source-backed
defaults and community-solved traps for each.[^description] React work belongs to
[using-reactjs](using-reactjs.md).[^description][^react]

## Scope

using-vuejs covers building, reviewing, debugging and refactoring Vue 3 or Nuxt applications:
components and props, reactivity and watchers, composables, Pinia state, Vue Router, SSR and
hydration, rendering performance, and Vue-focused tests.[^description] using-vuejs has the agent
triage before refactoring, repairing lost reactivity or unsafe effects before reorganizing
files.[^triage]

## Neighboring work

using-vuejs stops at Vue 2, React work, and a non-Vue project that only uses Vite.[^description] The
nearby work has one owner each:

| Work | Owner |
|---|---|
| React components and hooks | [using-reactjs](using-reactjs.md)[^react] |
| Inertia.js page props, visits and forms that never reach Vue behavior | [using-inertia](using-inertia.md)[^inertia] |
| A Vite-built project in plain JavaScript or TypeScript with no Vue | [using-javascript](using-javascript.md)[^javascript] |
| Styling, layout and Tailwind utilities in Vue templates | [using-tailwindcss](using-tailwindcss.md)[^tailwind] |
| A Vue 2 options-API application | no skill in the catalog; using-vuejs declines it[^description] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-vuejs reads `package.json` and the lockfile before using a version-gated API, gates `defineModel` on Vue 3.4 and `useId`, `useTemplateRef` and `onWatcherCleanup` on 3.5, and records any version assumption. | [Check the installed versions](../../skills/stacks/using-vuejs/SKILL.md#check-the-installed-versions) | [validation](../../bench/using-vuejs/validation.md) VUE-W04 and VUE-W07 |
| R2 | using-vuejs keeps reactive connections when unpacking state, with `toRefs()` for a reactive object and `storeToRefs()` for a Pinia store. | [Defaults and their failure modes](../../skills/stacks/using-vuejs/SKILL.md#defaults-and-their-failure-modes), [reactivity.md, Start with ref](../../skills/stacks/using-vuejs/references/reactivity.md#start-with-ref), [state-and-routing.md, Pinia traps](../../skills/stacks/using-vuejs/references/state-and-routing.md#pinia-traps) | [validation](../../bench/using-vuejs/validation.md) VUE-W01 |
| R3 | using-vuejs keeps `computed` getters pure, moving a side effect into an event handler or a watcher. | [Defaults and their failure modes](../../skills/stacks/using-vuejs/SKILL.md#defaults-and-their-failure-modes), [reactivity.md, Derive with pure computed](../../skills/stacks/using-vuejs/references/reactivity.md#derive-with-pure-computed) | [validation](../../bench/using-vuejs/validation.md) VUE-W02 |
| R4 | using-vuejs watches a getter rather than a value read once, and creates watchers synchronously so Vue stops them at unmount. | [Defaults and their failure modes](../../skills/stacks/using-vuejs/SKILL.md#defaults-and-their-failure-modes), [reactivity.md, Watch the actual source](../../skills/stacks/using-vuejs/references/reactivity.md#watch-the-actual-source) | [validation](../../bench/using-vuejs/validation.md) VUE-W03 |
| R5 | using-vuejs registers a cleanup for every listener, timer, observer, socket or request an effect starts, and cancels a stale request before it can overwrite newer state. | [Defaults and their failure modes](../../skills/stacks/using-vuejs/SKILL.md#defaults-and-their-failure-modes), [reactivity.md, Cancel invalidated work](../../skills/stacks/using-vuejs/references/reactivity.md#cancel-invalidated-work), [composables.md, Own every effect](../../skills/stacks/using-vuejs/references/composables.md#own-every-effect) | Not yet measured |
| R6 | using-vuejs keeps ownership one-way: props down and events up, with a child emitting a proposed value instead of mutating a prop or its nested data. | [Triage before refactoring](../../skills/stacks/using-vuejs/SKILL.md#triage-before-refactoring), [components.md, Keep ownership visible](../../skills/stacks/using-vuejs/references/components.md#keep-ownership-visible) | Not yet measured |
| R7 | using-vuejs creates user state per request during SSR, through Pinia or app-level `provide`, never in module scope. | [Defaults and their failure modes](../../skills/stacks/using-vuejs/SKILL.md#defaults-and-their-failure-modes), [ssr-and-nuxt.md, Create request-local state](../../skills/stacks/using-vuejs/references/ssr-and-nuxt.md#create-request-local-state) | [validation](../../bench/using-vuejs/validation.md) VUE-W05 |
| R8 | using-vuejs fetches in Nuxt component setup with `useFetch` or `useAsyncData`, so the server result transfers to hydration instead of the request repeating. | [Defaults and their failure modes](../../skills/stacks/using-vuejs/SKILL.md#defaults-and-their-failure-modes), [ssr-and-nuxt.md, Avoid Nuxt's double-fetch trap](../../skills/stacks/using-vuejs/references/ssr-and-nuxt.md#avoid-nuxts-double-fetch-trap) | Not yet measured |
| R9 | using-vuejs writes component tests that assert rendered DOM and emitted events, not internal `setup` state. | [Defaults and their failure modes](../../skills/stacks/using-vuejs/SKILL.md#defaults-and-their-failure-modes), [testing.md, Assert the public behavior](../../skills/stacks/using-vuejs/references/testing.md#assert-the-public-behavior) | [validation](../../bench/using-vuejs/validation.md) VUE-W08 |
| R10 | using-vuejs verifies a fix through rendered output, emitted events, cleanup and the original reproduction, reports each finding with its evidence, and labels a style preference as a preference. | [Triage before refactoring](../../skills/stacks/using-vuejs/SKILL.md#triage-before-refactoring), [Report findings as evidence](../../skills/stacks/using-vuejs/SKILL.md#report-findings-as-evidence) | [validation](../../bench/using-vuejs/validation.md) VUE-W06 and VUE-W08 |
| R11 | using-vuejs keeps credentials in private runtime config read by server routes, and never moves a secret under `runtimeConfig.public`. | [ssr-and-nuxt.md, Avoid Nuxt's double-fetch trap](../../skills/stacks/using-vuejs/references/ssr-and-nuxt.md#avoid-nuxts-double-fetch-trap) | Not yet measured |
| R12 | using-vuejs loads for Vue 3 and Nuxt work, including a cart total that never updates and never names Vue, and stays out of React, a non-Vue Vite project and Vue 2. | [SKILL.md description](../../skills/stacks/using-vuejs/SKILL.md) | [validation](../../bench/using-vuejs/validation.md) VUE-T01, VUE-T02, VUE-T03, VUE-T04, VUE-T05 and VUE-T06 |
| R13 | using-vuejs shapes code for its test: each rule a plain function or method that takes values and returns a result with no I/O or clock inside, I/O kept at a thin edge proven by one integration test, time and configuration passed in, and the rule tested with plain values and no mock of the project's own code. | [Shape code for its test](../../skills/stacks/using-vuejs/SKILL.md#shape-code-for-its-test) | Not yet measured |

## Protected requirements

using-vuejs protects four requirements: a privacy rule, a security rule, and two traps that fail with
no error.

- **R7, request-local SSR state.** using-vuejs'
  [ssr-and-nuxt.md, Create request-local state](../../skills/stacks/using-vuejs/references/ssr-and-nuxt.md#create-request-local-state) gives the
  reason: Vue documents module-scope SSR
  state as a cross-request data leak.
- **R11, no secret in public runtime config.** using-vuejs'
  [ssr-and-nuxt.md, Avoid Nuxt's double-fetch trap](../../skills/stacks/using-vuejs/references/ssr-and-nuxt.md#avoid-nuxts-double-fetch-trap)
  gives the reason:
  `runtimeConfig.public` holds values intentionally exposed to the client.
- **R5, cleanup and cancellation.** using-vuejs'
  [reactivity.md, Cancel invalidated work](../../skills/stacks/using-vuejs/references/reactivity.md#cancel-invalidated-work) gives the reason: an earlier request can finish
  after a later one and overwrite newer state.
- **R2, connected reactive state.** [Defaults and their failure modes](../../skills/stacks/using-vuejs/SKILL.md#defaults-and-their-failure-modes)
  gives the reason: destructuring a reactive
  object or Pinia store disconnects its values at setup.

## Benchmark history

using-vuejs has no recorded result in [Benchmark history](../reports/benchmarks.md#using-vuejs):
`bench/results/using-vuejs/` holds no file, and the validation record lists Claude Code as pending
and Codex as not run.[^validation]

## Known gaps

using-vuejs has never been measured: no case in the validation record is marked passed, and no case
exercises a live Nuxt server, so SSR cases grade only the decision and the proof demanded.[^validation]
R5, R6, R8
and R11 have no case, and the cases carry one expected behavior each rather than rubric
items.[^validation]

[^description]: [SKILL.md, description](../../skills/stacks/using-vuejs/SKILL.md) loads using-vuejs
    for Vue 3 and Nuxt applications, lists the areas it covers, says it supplies source-backed defaults
    and community-solved traps, and declines Vue 2, React and a non-Vue project that only uses Vite.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-vuejs/SKILL.md#use-vue-and-nuxt) makes state
    ownership, reactive dependencies and effect lifetimes explicit.
[^defaults]: [SKILL.md, Defaults and their failure modes](../../skills/stacks/using-vuejs/SKILL.md#defaults-and-their-failure-modes)
    pairs each default with the failure it prevents, among them disconnected values, a number read
    once and stale writes.
[^triage]: [SKILL.md, Triage before refactoring](../../skills/stacks/using-vuejs/SKILL.md#triage-before-refactoring)
    has the agent reproduce the symptom and repair lost reactivity or unsafe effects before
    reorganizing files.
[^react]: [using-reactjs' SKILL.md](../../skills/stacks/using-reactjs/SKILL.md) loads for React
    components and hooks, and declines Vue.
[^inertia]: [using-inertia's SKILL.md](../../skills/stacks/using-inertia/SKILL.md) loads for Inertia.js
    work, and declines Vue behavior that does not cross the Inertia boundary.
[^javascript]: [using-javascript's SKILL.md](../../skills/stacks/using-javascript/SKILL.md) loads for
    JavaScript or TypeScript outside a component framework's model, and declines Vue reactivity work.
[^tailwind]: [using-tailwindcss' SKILL.md](../../skills/stacks/using-tailwindcss/SKILL.md) loads for
    styling a web interface and for Tailwind CSS v4.
[^validation]: [validation.md](../../bench/using-vuejs/validation.md) lists trigger cases VUE-T01 to
    T06 and workflow cases VUE-W01 to W08, each with one expected behavior; under Provider evidence,
    Claude Code pending, Codex not run and no case marked passed; and under Limits, no case run against a
    live Nuxt server.
