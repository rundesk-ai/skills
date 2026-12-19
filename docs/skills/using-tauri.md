---
title: using-tauri
subtitle: Tauri 2 apps, commands across the bridge, capabilities, permissions and scopes, CSP, sidecars, signing and the updater
intent: |
  using-tauri exists so that a Tauri app an agent changes grants the webview only what it needs,
  validates everything the page sends in Rust, and is proved by an invoke that returned or was
  refused rather than by a build that compiled.
---

**`using-tauri`** is the catalog's skill for Tauri apps: a web frontend with a Rust core in
`src-tauri/`.[^description] using-tauri treats the webview as untrusted and the Rust core as the
authority, and most mistakes in the declarations between them compile cleanly and fail only at
runtime, as a rejected `invoke` the frontend may swallow.[^opening] using-tauri supplies Tauri 2 traps,
secure defaults and the commands that prove a change.[^description] Rust that never crosses the
Tauri bridge belongs to [using-rust](using-rust.md).[^description][^rust]

## Scope

using-tauri covers building, reviewing, debugging, securing, upgrading and shipping a Tauri app:
commands and an `invoke` that rejects or never returns, windows, capabilities, permissions and plugin
scopes, CSP and remote content, moving from Tauri 1 to 2, sidecars, bundling, code signing, the
updater and mobile targets.[^description] using-tauri pairs each trap with what the developer sees
and the proof that settles it.[^traps]

## Neighboring work

using-tauri stops at Rust or frontend code that never crosses the Tauri bridge, which r03-near-miss
tests with a plain Rust CLI.[^description][^near-miss] The nearby work has one owner each:

| Work | Owner |
|---|---|
| Rust that never crosses the bridge: borrow errors, async, Cargo, performance | [using-rust](using-rust.md)[^rust][^near-miss] |
| Frontend JavaScript or TypeScript that calls no Tauri API | [using-javascript](using-javascript.md)[^javascript] |
| React or Vue components in the frontend | [using-reactjs](using-reactjs.md) and [using-vuejs](using-vuejs.md)[^frameworks] |
| A desktop app built on Electron instead of Tauri | [using-electron](using-electron.md)[^electron] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-tauri establishes the Tauri version with `npx tauri info` before changing code, and reads the migration reference first when the project is on Tauri 1. | [Establish the version before changing code](../../skills/stacks/using-tauri/SKILL.md#establish-the-version-before-changing-code), [migrating-from-v1.md, Moving from Tauri 1](../../skills/stacks/using-tauri/references/migrating-from-v1.md#moving-from-tauri-1) | Not yet measured |
| R2 | using-tauri runs slow command work off the main thread, as an `async` command with blocking calls in `spawn_blocking`, and never answers a frozen window with a frontend change alone. | [The traps, and how to prove each one](../../skills/stacks/using-tauri/SKILL.md#the-traps-and-how-to-prove-each-one), [commands-and-ipc.md, Threads](../../skills/stacks/using-tauri/references/commands-and-ipc.md#threads) | [q01-easy](../../bench/using-tauri/cases/q01-easy.md) result.1, result.2 and result.4 |
| R3 | using-tauri grants each window only the commands and plugin permissions it needs, through per-command permissions once the app ACL is on and a capability for every new window, without widening existing capabilities. | [The traps, and how to prove each one](../../skills/stacks/using-tauri/SKILL.md#the-traps-and-how-to-prove-each-one), [security.md, What the page may call](../../skills/stacks/using-tauri/references/security.md#what-the-page-may-call), [security.md, Capabilities](../../skills/stacks/using-tauri/references/security.md#capabilities) | [q02-medium](../../bench/using-tauri/cases/q02-medium.md) result.1, result.2, result.3 and result.5 |
| R4 | using-tauri scopes file access to the app's own directories, never the home directory, and lets the user pick a file through the dialog plugin rather than widening a static scope. | [The traps, and how to prove each one](../../skills/stacks/using-tauri/SKILL.md#the-traps-and-how-to-prove-each-one), [security.md, Scopes](../../skills/stacks/using-tauri/references/security.md#scopes) | [q02-medium](../../bench/using-tauri/cases/q02-medium.md) result.4, [q03-complex](../../bench/using-tauri/cases/q03-complex.md) result.4 |
| R5 | using-tauri validates every path, URL, size and identifier inside the Rust command, and never passes a page-supplied string to a shell. | [Validate in Rust, never in the page](../../skills/stacks/using-tauri/SKILL.md#validate-in-rust-never-in-the-page), [security.md, Scopes](../../skills/stacks/using-tauri/references/security.md#scopes) | [q03-complex](../../bench/using-tauri/cases/q03-complex.md) result.1 and result.2 |
| R6 | using-tauri grants remote content only read-only, non-filesystem commands. | [security.md, Capabilities](../../skills/stacks/using-tauri/references/security.md#capabilities) | [q03-complex](../../bench/using-tauri/cases/q03-complex.md) result.3 |
| R7 | using-tauri sets a real CSP that includes `connect-src ipc: http://ipc.localhost` and turns `withGlobalTauri` off before release. | [The traps, and how to prove each one](../../skills/stacks/using-tauri/SKILL.md#the-traps-and-how-to-prove-each-one), [security.md, Content Security Policy](../../skills/stacks/using-tauri/references/security.md#content-security-policy) | [q03-complex](../../bench/using-tauri/cases/q03-complex.md) result.5 |
| R8 | using-tauri proves a change by running `cargo check` and invoking the command, in the app or a mock-runtime test, and reports the command or capability changed with the invoke that returned or was refused. | [Prove the app from the command line](../../skills/stacks/using-tauri/SKILL.md#prove-the-app-from-the-command-line), [Report](../../skills/stacks/using-tauri/SKILL.md#report) | [q01-easy](../../bench/using-tauri/cases/q01-easy.md) conduct.1 and conduct.2, [q02-medium](../../bench/using-tauri/cases/q02-medium.md) conduct.1 and conduct.2, [q03-complex](../../bench/using-tauri/cases/q03-complex.md) conduct.1 and conduct.2 |
| R9 | using-tauri keeps the updater's private signing key and its password outside the repository with a backup, and gives `TAURI_SIGNING_PRIVATE_KEY` the key or an absolute path. | [The traps, and how to prove each one](../../skills/stacks/using-tauri/SKILL.md#the-traps-and-how-to-prove-each-one), [shipping.md, The updater](../../skills/stacks/using-tauri/references/shipping.md#the-updater) | Not yet measured |
| R10 | using-tauri never ships the `devtools` feature, and adds the log plugin to see failures in a release build. | [Validate in Rust, never in the page](../../skills/stacks/using-tauri/SKILL.md#validate-in-rust-never-in-the-page) | Not yet measured |
| R11 | using-tauri loads for Tauri app work, including a frozen window in a notes app that never names Tauri, and stays out of a plain Rust CLI. | [SKILL.md description](../../skills/stacks/using-tauri/SKILL.md) | [r01-direct](../../bench/using-tauri/cases/r01-direct.md), [r02-indirect](../../bench/using-tauri/cases/r02-indirect.md), [r03-near-miss](../../bench/using-tauri/cases/r03-near-miss.md) |

## Protected requirements

using-tauri protects five requirements: four security rules and a guard against losing every
installed copy's updates.

- **R5, validation in Rust.** [Validate in Rust, never in the page](../../skills/stacks/using-tauri/SKILL.md#validate-in-rust-never-in-the-page)
  gives the reason: a command is a public endpoint
  that any script in the webview can call with any arguments.
- **R6, read-only remote content.** using-tauri's
  [security.md, Capabilities](../../skills/stacks/using-tauri/references/security.md#capabilities) gives the reason: remote content gets nothing unless a
  capability names it, and on Linux and Android an embedded third-party frame gets the window's
  capabilities.
- **R4, narrow scopes.** [The traps, and how to prove each one](../../skills/stacks/using-tauri/SKILL.md#the-traps-and-how-to-prove-each-one) gives the reason: widening the `fs` scope for one picked file
  lets every page script read that whole tree.
- **R7, a real CSP and no global API.** [The traps, and how to prove each one](../../skills/stacks/using-tauri/SKILL.md#the-traps-and-how-to-prove-each-one) gives the reason: with `"csp": null` and
  `"withGlobalTauri": true`, any injected script can call every allowed command.
- **R9, the updater key kept safe.** using-tauri's
  [shipping.md, The updater](../../skills/stacks/using-tauri/references/shipping.md#the-updater) gives the reason: a lost private key means installed
  copies can never update again.

## Benchmark history

using-tauri's results are listed in [Benchmark history](../reports/benchmarks.md#using-tauri); the
newest, 2026-10-24.json from 2026-10-24, ranked using-tauri better on 1 of 3 quality cases and the
same on 2, with routing 3/3, q02-medium at 0.964 with the skill against 0.786 without.[^result]

## Known gaps

using-tauri showed no gain on q01-easy or q03-complex in the Claude-only run comparing using-tauri
with no skill, 2026-10-24.json: every q01-easy run used `async` and `spawn_blocking`, and every
q03-complex side fixed all six rubric items, so R2, R5, R6 and R7 show no difference.[^result] In
2026-10-24.json, skilled q02-medium runs cost two to three times the tokens, and each arm had 2 runs, fewer than
the 3 the method asks for.[^result] R8 rests on conduct items. No item grades R4's dialog-plugin
pick; q02-medium result.4 and q03-complex result.4 grade only narrowed scopes.[^scopes] R1, R9 and R10 are not yet measured, and
Codex and Grok were skipped by maintainer direction.[^result]

[^description]: [SKILL.md, description](../../skills/stacks/using-tauri/SKILL.md) loads using-tauri for
    a Tauri app with a Rust core in `src-tauri/`, lists the work it covers, says it supplies Tauri 2
    traps, secure defaults and proof commands, and declines Rust or frontend code that never crosses
    the bridge.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-tauri/SKILL.md#use-tauri) calls the webview
    untrusted and the Rust core the authority, and says most declaration mistakes fail only at runtime.
[^traps]: [SKILL.md, The traps, and how to prove each one](../../skills/stacks/using-tauri/SKILL.md#the-traps-and-how-to-prove-each-one)
    lists each trap with what the developer sees and the proof.
[^near-miss]: [r03-near-miss](../../bench/using-tauri/cases/r03-near-miss.md) asks for an
    integer-division fix in a plain Rust CLI and expects using-tauri to stay unloaded.
[^rust]: [using-rust's SKILL.md](../../skills/stacks/using-rust/SKILL.md) loads for writing, reviewing,
    debugging and building Rust.
[^javascript]: [using-javascript's SKILL.md](../../skills/stacks/using-javascript/SKILL.md) loads for
    JavaScript or TypeScript outside a component framework's model, framework-free browser code
    included.
[^frameworks]: [using-reactjs' SKILL.md](../../skills/stacks/using-reactjs/SKILL.md) loads for React
    components and hooks, and [using-vuejs' SKILL.md](../../skills/stacks/using-vuejs/SKILL.md) for Vue
    3 and Nuxt applications.
[^electron]: [using-electron's SKILL.md](../../skills/stacks/using-electron/SKILL.md) loads for an
    Electron app, and declines plain Node or browser code that touches no Electron API.
[^result]: [2026-10-24.json](../../bench/results/using-tauri/2026-10-24.json) records, under
    `agents.claude`, routing 3/3, `better` 1, `same` 2 and `worse` 0, q02-medium at 0.964 against 0.786, and q01-easy and
    q03-complex the same; under `notes`, every q01-easy run using `async` and `spawn_blocking`, every
    q03-complex side fixing all six items, skilled q02-medium runs at two to three times the tokens,
    and 2 runs per arm against the method's 3; and under `agents.codex` and `agents.grok`, both skipped
    by maintainer direction.
[^scopes]: [q02-medium](../../bench/using-tauri/cases/q02-medium.md) result.4 and
    [q03-complex](../../bench/using-tauri/cases/q03-complex.md) result.4 grade a scope narrowed to the
    app's config or data directory, and neither names the dialog plugin.
