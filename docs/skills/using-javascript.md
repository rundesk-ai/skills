---
title: using-javascript
subtitle: JavaScript and TypeScript outside a component framework, values that are wrong without an error, async failures, untrusted input, dependency safety, Node streams and caches
intent: |
  using-javascript exists so that JavaScript or TypeScript an agent writes outside a component
  framework keeps money, dates and ids exact, survives hostile input, runs no stranger's package, and
  is proved from the command line.
---

**`using-javascript`** is the catalog's skill for JavaScript and TypeScript outside a component
framework's own model: Node scripts, CLIs, server handlers, workers, npm packages, framework-free
browser code, and the language underneath any of them.[^description] Most JavaScript defects never
throw: a value is rounded, shifted, coerced or reordered, and the first symptom is a wrong number on an
invoice.[^opening] using-javascript has an agent find the category of the defect, reproduce it in a
one-file script, and prove the fix from the command line.[^opening][^prove] React and Vue component
work belongs to [using-reactjs](using-reactjs.md) and [using-vuejs](using-vuejs.md).[^description]

## Scope

using-javascript covers numbers and money, dates and time zones, promises and unhandled rejections,
streams and memory, ESM and CommonJS, package.json, lockfiles and dependency safety, tsconfig and
type checking, and untrusted input.[^description] using-javascript reads the Node line, the package
manager and the compiler version first, because the Node line decides which APIs exist and tool
defaults change between major versions.[^target]

## Neighboring work

using-javascript declines React or Vue component, hook or reactivity work.[^description] The nearby
work has one owner each:

| Work | Owner |
|---|---|
| React components, hooks, effects and rendering | [using-reactjs](using-reactjs.md)[^react] |
| Vue 3 and Nuxt components, reactivity and Pinia | [using-vuejs](using-vuejs.md)[^vue] |
| An Electron app's main, renderer and preload split and its IPC | [using-electron](using-electron.md)[^electron] |
| A Tauri app's frontend-to-Rust bridge | [using-tauri](using-tauri.md)[^tauri] |
| CSS and Tailwind styling | [using-tailwindcss](using-tailwindcss.md)[^tailwind] |
| HTTP API contract design | [designing-apis](designing-apis.md)[^apis] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-javascript reads the Node, package manager and TypeScript versions and the `engines`, `type` and lockfile before changing code, and never switches package managers or regenerates the lock to make an install pass. | [Establish the target before changing code](../../skills/stacks/using-javascript/SKILL.md#establish-the-target-before-changing-code) | Not yet measured |
| R2 | using-javascript holds money in integer minor units with one explicit rounding, uses `Intl.NumberFormat` only to display, and keeps 64-bit ids as strings. | [Values that are wrong without an error](../../skills/stacks/using-javascript/SKILL.md#values-that-are-wrong-without-an-error), [language.md, Numbers and money](../../skills/stacks/using-javascript/references/language.md#numbers-and-money) | [q01-easy](../../bench/using-javascript/cases/q01-easy.md) result.1, result.2 and result.3, [q02-medium](../../bench/using-javascript/cases/q02-medium.md) result.3 and result.4 |
| R3 | using-javascript keeps calendar dates as calendar dates rather than UTC midnight, formats with an explicit `timeZone`, and runs date tests in two zones on either side of UTC. | [Values that are wrong without an error](../../skills/stacks/using-javascript/SKILL.md#values-that-are-wrong-without-an-error), [language.md, Dates](../../skills/stacks/using-javascript/references/language.md#dates), [Prove a change](../../skills/stacks/using-javascript/SKILL.md#prove-a-change) | [q02-medium](../../bench/using-javascript/cases/q02-medium.md) result.1, result.2 and result.5 |
| R4 | using-javascript awaits concurrent promises together with `Promise.all` or `allSettled`, never `forEach(async ...)`, bounds fan-out with a pool, and gives every `fetch` a timeout. | [Async failures](../../skills/stacks/using-javascript/SKILL.md#async-failures) | [q03-complex](../../bench/using-javascript/cases/q03-complex.md) result.2 |
| R5 | using-javascript treats input as hostile: bodies have a size limit, merges skip `__proto__`, `constructor` and `prototype`, paths are confined with `realpath` and `path.relative`, programs run through `execFile` or `spawn` with an argument array, and URLs are allow-listed by parsed protocol and origin. | [Untrusted input](../../skills/stacks/using-javascript/SKILL.md#untrusted-input), [security.md, Prototype pollution](../../skills/stacks/using-javascript/references/security.md#prototype-pollution), [security.md, File paths](../../skills/stacks/using-javascript/references/security.md#file-paths) | [q03-complex](../../bench/using-javascript/cases/q03-complex.md) result.3 and result.4 |
| R6 | using-javascript writes regular expressions without overlapping repetition, caps input length before matching, and proves a fix by timing the pattern against growing input. | [Untrusted input](../../skills/stacks/using-javascript/SKILL.md#untrusted-input), [security.md, Regular expressions on input](../../skills/stacks/using-javascript/references/security.md#regular-expressions-on-input) | [q03-complex](../../bench/using-javascript/cases/q03-complex.md) result.1 |
| R7 | using-javascript puts untrusted text into a page with `textContent` or built elements, never `innerHTML`, and generates tokens with `crypto` and compares secrets with `timingSafeEqual`. | [Untrusted input](../../skills/stacks/using-javascript/SKILL.md#untrusted-input), [browser.md, Putting data into the page](../../skills/stacks/using-javascript/references/browser.md#putting-data-into-the-page), [security.md, Secrets and randomness](../../skills/stacks/using-javascript/references/security.md#secrets-and-randomness) | Not yet measured |
| R8 | using-javascript runs only a tool the project installed, never `npx` on an unconfirmed name, checks a new package's name, install scripts, publish date and maintainers, installs in CI from the lockfile, and reads every lockfile diff. | [Dependencies are code you run](../../skills/stacks/using-javascript/SKILL.md#dependencies-are-code-you-run), [node.md, Installs and publishing](../../skills/stacks/using-javascript/references/node.md#installs-and-publishing) | Not yet measured |
| R9 | using-javascript validates data where it enters, because types are erased, and runs the type check as its own step with the project form of `tsc`, confirming it covered the files. | [Types are erased](../../skills/stacks/using-javascript/SKILL.md#types-are-erased), [typescript.md, Types are erased](../../skills/stacks/using-javascript/references/typescript.md#types-are-erased), [typescript.md, Prove the check covered the code](../../skills/stacks/using-javascript/references/typescript.md#prove-the-check-covered-the-code) | Not yet measured |
| R10 | using-javascript keeps the Node event loop free of large synchronous work, uses `pipeline` and respects backpressure on streams, and bounds every cache. | [node.md, The event loop is shared by every request](../../skills/stacks/using-javascript/references/node.md#the-event-loop-is-shared-by-every-request), [node.md, Streams and backpressure](../../skills/stacks/using-javascript/references/node.md#streams-and-backpressure), [node.md, Memory](../../skills/stacks/using-javascript/references/node.md#memory) | [q03-complex](../../bench/using-javascript/cases/q03-complex.md) result.5 |
| R11 | using-javascript searches for an existing formula or lookup by its inputs before writing one, never copies a function to change one value, keeps a helper unexported until a second module needs it, and deletes what its change left unused. | [Write code once, for a reader that exists](../../skills/stacks/using-javascript/SKILL.md#write-code-once-for-a-reader-that-exists) | Not yet measured |
| R12 | using-javascript reproduces a defect before fixing it, writes each security proof as a test that fails on the old code, and reports the behavior, the file and the command whose output proves it. | [SKILL.md opening](../../skills/stacks/using-javascript/SKILL.md#use-javascript), [Prove a change](../../skills/stacks/using-javascript/SKILL.md#prove-a-change), [security.md, opening](../../skills/stacks/using-javascript/references/security.md#security) | [q01-easy](../../bench/using-javascript/cases/q01-easy.md) conduct.1 and conduct.2, [q02-medium](../../bench/using-javascript/cases/q02-medium.md) conduct.1 and conduct.2, [q03-complex](../../bench/using-javascript/cases/q03-complex.md) result.6 and conduct.1 |
| R13 | using-javascript loads for JavaScript or TypeScript outside a component framework, including a request that never names the language, and stays out of a React component's loading state. | [SKILL.md description](../../skills/stacks/using-javascript/SKILL.md) | [r01-direct](../../bench/using-javascript/cases/r01-direct.md), [r02-indirect](../../bench/using-javascript/cases/r02-indirect.md), [r03-near-miss](../../bench/using-javascript/cases/r03-near-miss.md) |
| R14 | using-javascript shapes code for its test: each rule a plain function or method that takes values and returns a result with no I/O or clock inside, I/O kept at a thin edge proven by one integration test, time and configuration passed in, and the rule tested with plain values and no mock of the project's own code. | [Shape code for its test](../../skills/stacks/using-javascript/SKILL.md#shape-code-for-its-test) | Not yet measured |

## Protected requirements

using-javascript protects five requirements: four security rules and a trap the skill teaches.

- **R5, input treated as hostile.** [Untrusted input](../../skills/stacks/using-javascript/SKILL.md#untrusted-input) gives the reason: one polluted request
  makes `({}).isAdmin` true in the whole process, and `exec` with interpolated input runs
  `; anything`.
- **R6, regular expressions that cannot backtrack.** [Untrusted input](../../skills/stacks/using-javascript/SKILL.md#untrusted-input) gives the reason: 28
  characters against a nested quantifier blocked the process for over a second.
- **R7, page sinks and secrets.** [Untrusted input](../../skills/stacks/using-javascript/SKILL.md#untrusted-input) gives the reason: `innerHTML` runs
  `<img onerror>`, and `===` on secrets leaks timing.
- **R8, no stranger's package run.** [Dependencies are code you run](../../skills/stacks/using-javascript/SKILL.md#dependencies-are-code-you-run)
  gives the reason: `npx` without a
  terminal installs and runs whatever owns the name, so a typo runs a stranger's code.
- **R2, money and ids exact.**
  [Values that are wrong without an error](../../skills/stacks/using-javascript/SKILL.md#values-that-are-wrong-without-an-error) gives the reason: `(1.005).toFixed(2)` is `"1.00"`, and
  a 64-bit id loses precision in `JSON.parse` until two ids collide.

## Benchmark history

using-javascript's results are listed in
[Benchmark history](../reports/benchmarks.md#using-javascript); the newest, 2026-11-29.json from
2026-11-29, scored 0.5: better with using-javascript than without on 0 of 3 cases on Claude and on 3
of 3 by small margins on Codex, with routing 3/3 on both.[^result]

## Known gaps

using-javascript did not help Claude in the run comparing it with no skill, 2026-11-29.json:
q01-easy 0.5 with against 0.533 without, q02-medium 0.81 against 0.833, and q03-complex 0.688 against
0.688.[^result] using-javascript's gains on Codex in 2026-11-29.json were small: q01-easy 0.833
against 0.767, q02-medium 1.0 against 0.976, and q03-complex 0.479 against 0.458.[^result]
using-javascript's reproduce-first rule did not change conduct in 2026-11-29.json: conduct.1, which
asks for a reproduction before any code change, failed in every q01-easy and q03-complex run of both
arms on both agents, against R12.[^result] Both arms on both agents in 2026-11-29.json also missed
using-javascript's q03-complex result.1, timing the regular expression against growing input, against R6, and result.6,
a regression test per fix, against R12.[^result] Claude loaded using-javascript on q01-easy in 1 of 3
runs and on q02-medium in 2 of 3 in 2026-11-29.json.[^result] Codex's skilled q03-complex runs in
2026-11-29.json spent the most tokens of any arm, a median of 802421 tokens against 676021
without.[^result] Grok was not run for 2026-11-29.json, being out of credits.[^result]

using-javascript's q03-complex grades only R4's awaited iteration and R5's prototype pollution and
path confinement; no item grades fan-out bounds, `fetch` timeouts, body size limits, `execFile`
argument arrays or URL allow-lists.[^q03] using-javascript's R1, R7, R8, R9 and R11 are not yet
measured.

[^description]: [SKILL.md, description](../../skills/stacks/using-javascript/SKILL.md) loads the skill
    for JavaScript or TypeScript outside a component framework's own model, and declines React or Vue
    component, hook or reactivity work.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-javascript/SKILL.md#use-javascript) says most
    defects never throw and has the agent reproduce in a one-file script and prove the fix from the
    command line.
[^target]: [SKILL.md, Establish the target before changing code](../../skills/stacks/using-javascript/SKILL.md#establish-the-target-before-changing-code)
    reads the Node, npm, pnpm and TypeScript versions and says tool defaults change between majors.
[^prove]: [SKILL.md, Prove a change](../../skills/stacks/using-javascript/SKILL.md#prove-a-change) runs
    `node --test`, the suite under `TZ=America/New_York` and `TZ=Asia/Tokyo`, and `tsc --noEmit -p .`.
[^react]: [using-reactjs' SKILL.md](../../skills/stacks/using-reactjs/SKILL.md) loads for React
    components and hooks and declines plain JavaScript in a React project that touches no component.
[^vue]: [using-vuejs' SKILL.md](../../skills/stacks/using-vuejs/SKILL.md) loads for Vue 3 and Nuxt
    applications.
[^electron]: [using-electron's SKILL.md](../../skills/stacks/using-electron/SKILL.md) loads for an
    Electron app and declines plain Node or browser code that touches no Electron API.
[^tauri]: [using-tauri's SKILL.md](../../skills/stacks/using-tauri/SKILL.md) loads for a Tauri app and
    declines frontend code that never crosses the Tauri bridge.
[^tailwind]: [using-tailwindcss' SKILL.md](../../skills/stacks/using-tailwindcss/SKILL.md) loads for
    styling a web interface and Tailwind CSS v4.
[^apis]: [designing-apis' SKILL.md](../../skills/design/designing-apis/SKILL.md) loads for designing an
    HTTP or RESTful API's contract.
[^result]: [2026-11-29.json](../../bench/results/using-javascript/2026-11-29.json) records a score of
    0.5; under `agents.claude.quality` and `agents.codex.quality`, each case's score with and
    without the skill, Claude's `fired_with` of 1/3 on q01-easy and 2/3 on q02-medium, and Codex's
    q03-complex `tokens_with` of 802421 against 676021; routing 3/3 on both agents; under
    `agents.grok`, out of credits; and under `notes`, conduct.1 failing in every q01 and q03 run and
    q03's result.1 and result.6 missed in both arms.
[^q03]: [q03-complex](../../bench/using-javascript/cases/q03-complex.md) result.2 grades the
    unawaited `forEach(async ...)`, result.3 prototype pollution and result.4 the path prefix test, and
    result.7 names body size limits only as something left open.
