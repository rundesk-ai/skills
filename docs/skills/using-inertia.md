---
title: using-inertia
subtitle: the Inertia.js page protocol, public prop shapes, server authorization, visits and redirects, prop evaluation, history, SSR, and v2 to v3 upgrades
intent: |
  using-inertia exists so that an Inertia application an agent changes sends the browser only the
  fields each page needs, keeps routes, validation and authorization on the server, and does only the
  server work a request asks for.
---

**`using-inertia`** is the catalog's skill for Inertia.js applications: page responses and props,
visits and forms, partial or deferred data, shared state, authorization exposure, history, assets,
SSR, and adapter or major-version compatibility.[^description] using-inertia treats Inertia as a
server-driven page protocol, where the server owns routes, validation, authorization and redirects,
page props are a public wire format, and a mutation redirects to the next page.[^opening] A whole
model passed as a prop sends every serialized field to the browser, including fields added
later.[^replacements] using-inertia covers the protocol only; behavior that never crosses the Inertia
boundary belongs to [using-laravel](using-laravel.md), [using-vuejs](using-vuejs.md) or
[using-reactjs](using-reactjs.md).[^opening][^description]

## Scope

using-inertia covers building, reviewing, debugging and upgrading an Inertia.js application, with
adapter-neutral defaults for server and client adapters.[^description] The client package and server
adapter versions are recorded separately before any code changes, because they version
independently and v2 examples name APIs removed in v3.[^order]

## Neighboring work

using-inertia declines a conventional API SPA, Blade-only pages, Livewire work, and Laravel, Vue or
React behavior that does not cross the Inertia boundary.[^description] The nearby work has one owner
each:

| Work | Owner |
|---|---|
| Laravel controllers, Eloquent, queues, Blade and backend behavior | [using-laravel](using-laravel.md)[^laravel] |
| Vue 3 components, reactivity, Pinia and Vue Router | [using-vuejs](using-vuejs.md)[^vue] |
| React components, hooks and rendering | [using-reactjs](using-reactjs.md)[^react] |
| A JSON HTTP API for a standalone SPA | [designing-apis](designing-apis.md)[^apis] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-inertia records the client package and server adapter versions separately before interpreting advice. | [Work in this order](../../skills/stacks/using-inertia/SKILL.md#work-in-this-order), [migration.md, Identify both installed halves](../../skills/stacks/using-inertia/references/migration.md#identify-both-installed-halves) | [validation](../../bench/using-inertia/validation.md) INR-W04 and INR-W07 |
| R2 | using-inertia shapes every page prop explicitly, such as `$user->only('id', 'name')`, instead of passing a whole model, and keeps shared data to small global values. | [Prefer failure-preventing replacements](../../skills/stacks/using-inertia/SKILL.md#prefer-failure-preventing-replacements), [core.md, Make the prop contract public on purpose](../../skills/stacks/using-inertia/references/core.md#make-the-prop-contract-public-on-purpose), [data-loading.md, Keep shared data small](../../skills/stacks/using-inertia/references/data-loading.md#keep-shared-data-small) | Not yet measured |
| R3 | using-inertia enforces authorization on the server endpoint for every permission prop, because hiding a button prevents no crafted request. | [Prefer failure-preventing replacements](../../skills/stacks/using-inertia/SKILL.md#prefer-failure-preventing-replacements), [core.md, Make the prop contract public on purpose](../../skills/stacks/using-inertia/references/core.md#make-the-prop-contract-public-on-purpose) | [validation](../../bench/using-inertia/validation.md) INR-W05 |
| R4 | using-inertia wraps an expensive prop a partial reload may skip in a closure, and tells reduced response data apart from reduced server work. | [Prefer failure-preventing replacements](../../skills/stacks/using-inertia/SKILL.md#prefer-failure-preventing-replacements), [data-loading.md, Choose prop evaluation deliberately](../../skills/stacks/using-inertia/references/data-loading.md#choose-prop-evaluation-deliberately) | [validation](../../bench/using-inertia/validation.md) INR-W01 |
| R5 | using-inertia sends a page-changing request as an Inertia visit answered by a redirect, and keeps `useHttp` or plain HTTP for requests that should cause no page visit. | [Work in this order](../../skills/stacks/using-inertia/SKILL.md#work-in-this-order), [core.md, Match the request to its intended response](../../skills/stacks/using-inertia/references/core.md#match-the-request-to-its-intended-response) | [validation](../../bench/using-inertia/validation.md) INR-W02 |
| R6 | using-inertia returns an explicit `null` for a conditional once prop when its condition becomes false, so remembered data does not survive. | [Prefer failure-preventing replacements](../../skills/stacks/using-inertia/SKILL.md#prefer-failure-preventing-replacements), [data-loading.md, Overwrite conditional once props](../../skills/stacks/using-inertia/references/data-loading.md#overwrite-conditional-once-props) | [validation](../../bench/using-inertia/validation.md) INR-W03 |
| R7 | using-inertia resets a merged collection when its filters change, and bounds polling, prefetching and infinite scroll. | [data-loading.md, Bound repeated requests and merged state](../../skills/stacks/using-inertia/references/data-loading.md#bound-repeated-requests-and-merged-state) | [validation](../../bench/using-inertia/validation.md) INR-W08 |
| R8 | using-inertia encrypts the history of privileged pages and clears it on logout, excludes remembered password fields, and keeps asset versioning on. | [core.md, Protect history and deployed assets](../../skills/stacks/using-inertia/references/core.md#protect-history-and-deployed-assets), [core.md, Match the request to its intended response](../../skills/stacks/using-inertia/references/core.md#match-the-request-to-its-intended-response), [anti-patterns.md, Inertia symptom map](../../skills/stacks/using-inertia/references/anti-patterns.md#inertia-symptom-map) | Not yet measured |
| R9 | using-inertia keeps browser-only work behind client lifecycle boundaries and makes tests throw on SSR failure, verifying returned HTML rather than client hydration. | [Prefer failure-preventing replacements](../../skills/stacks/using-inertia/SKILL.md#prefer-failure-preventing-replacements), [core.md, Make SSR failures visible](../../skills/stacks/using-inertia/references/core.md#make-ssr-failures-visible) | [validation](../../bench/using-inertia/validation.md) INR-W06 |
| R10 | using-inertia tests the seam: redirects, validation, partial reloads, fields that must never ship, deferred props and SSR output where enabled. | [Work in this order](../../skills/stacks/using-inertia/SKILL.md#work-in-this-order), [core.md, Test the seam](../../skills/stacks/using-inertia/references/core.md#test-the-seam) | Not yet measured |
| R11 | using-inertia upgrades v2 to v3 from both changelogs, the rename map and a republished adapter configuration, then exercises a mutation redirect, a validation failure, an upload, a partial reload and SSR. | [migration.md, Fix high-impact v3 breaks](../../skills/stacks/using-inertia/references/migration.md#fix-high-impact-v3-breaks), [migration.md, Upgrade with evidence](../../skills/stacks/using-inertia/references/migration.md#upgrade-with-evidence) | [validation](../../bench/using-inertia/validation.md) INR-W04 |
| R12 | using-inertia loads for the Inertia protocol seam, including a request that never names Inertia, and stays out of a conventional API SPA, Blade-only pages, Livewire, and Laravel, Vue or React behavior that does not cross the Inertia boundary, which INR-T03, INR-T04 and INR-T05 test. | [SKILL.md description](../../skills/stacks/using-inertia/SKILL.md) | [validation](../../bench/using-inertia/validation.md) INR-T01, INR-T02, INR-T03, INR-T04, INR-T05 and INR-T06 |

## Protected requirements

using-inertia protects three requirements, each a security rule the skill teaches.

- **R2, props shaped on purpose.** using-inertia's
  [core.md, Make the prop contract public on purpose](../../skills/stacks/using-inertia/references/core.md#make-the-prop-contract-public-on-purpose)
  gives the reason: every prop is serialized for the
  browser, so a component cannot be relied on to ignore sensitive fields.
- **R3, server authorization.** using-inertia's
  [core.md, Make the prop contract public on purpose](../../skills/stacks/using-inertia/references/core.md#make-the-prop-contract-public-on-purpose)
  gives the reason: a hidden button cannot prevent a crafted
  request.
- **R8, history protected.** using-inertia's
  [anti-patterns.md, Inertia symptom map](../../skills/stacks/using-inertia/references/anti-patterns.md#inertia-symptom-map) gives the reason: without encryption and clearing, logout
  history reveals an earlier privileged page.

## Benchmark history

using-inertia has no recorded benchmark:
[Benchmark history](../reports/benchmarks.md#using-inertia) lists none, and `bench/results/` holds no
folder for using-inertia.[^validation]

## Known gaps

using-inertia's validation record defines trigger and workflow cases but marks none passed: the
Claude Code sample is pending and Codex has not been run.[^validation] R2, R8 and R10 have no workflow
case: INR-T02 grades only whether using-inertia loads, not the prop shape.[^validation] INR-W07 grades
a stop-and-name behavior for an unknown adapter version, which no section instructs.[^validation][^order]
INR-W04 grades only R11's rename map, not the mutation redirect, validation failure, upload, partial
reload and SSR it must exercise, and INR-W08 grades only R7's reset, not bounded polling, prefetch or
infinite scroll.[^validation]

[^description]: [SKILL.md, description](../../skills/stacks/using-inertia/SKILL.md) loads the skill for
    building, reviewing, debugging or upgrading an Inertia.js application, and declines a conventional
    API SPA, Blade-only pages, Livewire, and Laravel, Vue or React behavior that does not cross the
    Inertia boundary.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-inertia/SKILL.md#use-inertia) treats Inertia
    as a server-driven page protocol and leaves behavior that never crosses the boundary to the
    framework.
[^replacements]: [SKILL.md, Prefer failure-preventing replacements](../../skills/stacks/using-inertia/SKILL.md#prefer-failure-preventing-replacements)
    says a whole model as a prop sends every serialized field, including fields added later.
[^order]: [SKILL.md, Work in this order](../../skills/stacks/using-inertia/SKILL.md#work-in-this-order)
    records both versions first because they are independent and v2 examples name APIs removed in v3.
[^laravel]: [using-laravel's SKILL.md](../../skills/stacks/using-laravel/SKILL.md) loads for Laravel
    backend behavior, Blade included.
[^vue]: [using-vuejs' SKILL.md](../../skills/stacks/using-vuejs/SKILL.md) loads for Vue 3 and Nuxt
    applications.
[^react]: [using-reactjs' SKILL.md](../../skills/stacks/using-reactjs/SKILL.md) loads for React
    components and hooks.
[^apis]: [designing-apis' SKILL.md](../../skills/design/designing-apis/SKILL.md) loads for designing an
    HTTP or RESTful API.
[^validation]: [validation.md](../../bench/using-inertia/validation.md) lists cases INR-T01 to INR-T06
    and INR-W01 to INR-W08, records the last verification as not yet run against a live provider
    matrix, and marks no case passed.
