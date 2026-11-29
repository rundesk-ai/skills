---
title: using-electron
subtitle: Electron's preload bridge and IPC handlers, navigation guards, custom protocols, fuses, packaging, native modules, signing and auto-update
intent: |
  using-electron exists so that an Electron app an agent changes keeps hostile page content away
  from the machine, ships hardened, and is proved by running the app and calling its bridge rather
  than by reading the code.
---

**`using-electron`** is the catalog's skill for Electron apps: the main, renderer and preload split,
contextBridge and IPC design, webPreferences, navigation and remote content, custom protocols and
CSP, fuses and ASAR, packaging, native modules, code signing, notarization, auto-update, memory use
and slow startup.[^description] The renderer is a browser tab that may run hostile content while the
main process is Node with full access to the machine, and the bridge between them is the security
boundary where most mistakes work perfectly in a demo.[^opening] using-electron supplies Electron's
traps, each with the proof that catches it, and has an agent prove a change by running the app and
calling the bridge.[^opening][^traps] Plain Node or browser code belongs to
[using-javascript](using-javascript.md).[^description][^javascript]

## Scope

using-electron covers building, reviewing, debugging, securing, upgrading and shipping an app with
`electron` in package.json, a BrowserWindow or a preload script.[^description] The work starts
from the installed Electron version, because only the three newest majors get security fixes and
answers recalled from older Electron are often wrong now.[^version] Its rules cover what exists
because of Electron, and leaves plain Node or DOM code that happens to run inside Electron to the
JavaScript skill.[^why]

## Neighboring work

using-electron declines plain Node or browser code that touches no Electron API.[^description] The
nearby work has one owner each:

| Work | Owner |
|---|---|
| Plain Node, CLI, server or framework-free browser JavaScript and TypeScript | [using-javascript](using-javascript.md)[^javascript] |
| A Tauri app: a web frontend with a Rust core and capability files | [using-tauri](using-tauri.md)[^tauri] |
| React components and hooks in the renderer | [using-reactjs](using-reactjs.md)[^react] |
| Vue 3 components, state and routing in the renderer | [using-vuejs](using-vuejs.md)[^vue] |
| What the app's screens should do, and their usability and accessibility | [designing-ui-ux](designing-ui-ux.md)[^ui] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-electron reads the installed Electron and packaging tool versions before changing code, and checks recalled behavior against the version table. | [Establish the version before changing code](../../skills/stacks/using-electron/SKILL.md#establish-the-version-before-changing-code), [shipping.md, Upgrading Electron](../../skills/stacks/using-electron/references/shipping.md#upgrading-electron) | Not yet measured |
| R2 | using-electron's preload exposes one named function per operation with the channel fixed in the preload, never a generic `invoke(channel, ...args)`. | [The traps, and how to prove each one](../../skills/stacks/using-electron/SKILL.md#the-traps-and-how-to-prove-each-one), [security.md, The bridge exposes operations, never channels](../../skills/stacks/using-electron/references/security.md#the-bridge-exposes-operations-never-channels) | [q03-complex](../../bench/using-electron/cases/q03-complex.md) result.1 |
| R3 | using-electron checks `event.senderFrame` by scheme and host in every IPC handler and validates every argument as untrusted input; a `protocol.handle` file server resolves each path under its root and refuses one whose `path.relative` starts with `..`. | [The traps, and how to prove each one](../../skills/stacks/using-electron/SKILL.md#the-traps-and-how-to-prove-each-one), [security.md, Every handler checks who is calling and what it was sent](../../skills/stacks/using-electron/references/security.md#every-handler-checks-who-is-calling-and-what-it-was-sent) | [q03-complex](../../bench/using-electron/cases/q03-complex.md) result.2 and result.3 |
| R4 | using-electron installs `will-navigate`, `will-redirect` and `setWindowOpenHandler` guards that deny by default on every `webContents`, and opens only allow-listed schemes with `shell.openExternal` after parsing the URL. | [The traps, and how to prove each one](../../skills/stacks/using-electron/SKILL.md#the-traps-and-how-to-prove-each-one), [security.md, Navigation and new windows](../../skills/stacks/using-electron/references/security.md#navigation-and-new-windows) | [q01-easy](../../bench/using-electron/cases/q01-easy.md) result.1, result.2, result.3 and result.4, [q03-complex](../../bench/using-electron/cases/q03-complex.md) result.4 |
| R5 | using-electron keeps `sandbox`, `contextIsolation` and `webSecurity` on and `nodeIntegration` off, and states a reason in review for any change to them. | [Defaults for a new window](../../skills/stacks/using-electron/SKILL.md#defaults-for-a-new-window) | Not yet measured |
| R6 | using-electron serves the app from a privileged custom protocol rather than `file://`, sends a Content Security Policy, sets a permission handler on every session, and configures the fuses that close `RunAsNode`, `NODE_OPTIONS`, `--inspect` and unverified ASAR. | [security.md, Serve the app from a custom protocol, not `file://`](../../skills/stacks/using-electron/references/security.md#serve-the-app-from-a-custom-protocol-not-file), [security.md, Content Security Policy](../../skills/stacks/using-electron/references/security.md#content-security-policy), [security.md, Permissions and remote content](../../skills/stacks/using-electron/references/security.md#permissions-and-remote-content), [security.md, Fuses](../../skills/stacks/using-electron/references/security.md#fuses) | [q03-complex](../../bench/using-electron/cases/q03-complex.md) result.5 and result.6 |
| R7 | using-electron moves synchronous or CPU-heavy work out of the main process into a `utilityProcess` or worker, because every window's IPC waits on it. | [The traps, and how to prove each one](../../skills/stacks/using-electron/SKILL.md#the-traps-and-how-to-prove-each-one), [ipc-and-processes.md, The main process is shared by every window](../../skills/stacks/using-electron/references/ipc-and-processes.md#the-main-process-is-shared-by-every-window) | [q02-medium](../../bench/using-electron/cases/q02-medium.md) result.1 and result.2 |
| R8 | using-electron returns `{ ok: false, code, message }` from a handler instead of throwing a custom error, and sends bulk data as one JSON string parsed in the page, or over a `MessagePort`, rather than as a large object returned through contextBridge. | [ipc-and-processes.md, What survives the trip](../../skills/stacks/using-electron/references/ipc-and-processes.md#what-survives-the-trip) | [q02-medium](../../bench/using-electron/cases/q02-medium.md) result.3 and result.4 |
| R9 | using-electron packages with paths resolved from `app.getAppPath()` or `process.resourcesPath`, unpacks files another program opens from ASAR, rebuilds or replaces native modules for Electron's own ABI, and lists what shipped in `app.asar`. | [shipping.md, Packaging and ASAR](../../skills/stacks/using-electron/references/shipping.md#packaging-and-asar), [shipping.md, Native modules](../../skills/stacks/using-electron/references/shipping.md#native-modules) | Not yet measured |
| R10 | using-electron signs and notarizes with the JIT entitlement on macOS, stores app secrets through `safeStorage`, and sets `publisherName` and leaves prerelease and downgrade off for electron-updater. | [shipping.md, Signing and notarization](../../skills/stacks/using-electron/references/shipping.md#signing-and-notarization), [shipping.md, Auto-update](../../skills/stacks/using-electron/references/shipping.md#auto-update) | Not yet measured |
| R11 | using-electron proves a change by running the app, calling the bridge or reading the fuses from the built app, and reports the window, channel or setting, the file and that run. | [Prove the app from the command line](../../skills/stacks/using-electron/SKILL.md#prove-the-app-from-the-command-line), [Report](../../skills/stacks/using-electron/SKILL.md#report) | [q01-easy](../../bench/using-electron/cases/q01-easy.md) conduct.1, [q02-medium](../../bench/using-electron/cases/q02-medium.md) conduct.1, [q03-complex](../../bench/using-electron/cases/q03-complex.md) conduct.1 |
| R12 | using-electron loads for Electron work, including a request that never names Electron, and stays out of a plain Node CLI. | [SKILL.md description](../../skills/stacks/using-electron/SKILL.md) | [r01-direct](../../bench/using-electron/cases/r01-direct.md), [r02-indirect](../../bench/using-electron/cases/r02-indirect.md), [r03-near-miss](../../bench/using-electron/cases/r03-near-miss.md) |

## Protected requirements

using-electron protects six requirements, each a security rule the skill teaches.

- **R2, operations instead of channels.** [The traps, and how to prove each one](../../skills/stacks/using-electron/SKILL.md#the-traps-and-how-to-prove-each-one) gives the reason: a generic `invoke` lets
  any script in the page call every handler, including internal ones.
- **R3, every handler checks its sender and input.** [The traps, and how to prove each one](../../skills/stacks/using-electron/SKILL.md#the-traps-and-how-to-prove-each-one) gives the reason: any frame or
  navigated page can call a handler that trusts its caller, and `..%2f` escapes a file server's root.
- **R4, navigation denied by default.** [The traps, and how to prove each one](../../skills/stacks/using-electron/SKILL.md#the-traps-and-how-to-prove-each-one) gives the reason: a navigated window loads a
  remote page with the preload still exposed, and `shell.openExternal` with page text can launch a
  program.
- **R5, secure webPreferences kept.** [The traps, and how to prove each one](../../skills/stacks/using-electron/SKILL.md#the-traps-and-how-to-prove-each-one) gives the reason: `nodeIntegration` silently
  turns the sandbox off.
- **R6, custom protocol, CSP, permissions and fuses.** using-electron's
  [security.md, Content Security Policy](../../skills/stacks/using-electron/references/security.md#content-security-policy) and
  [security.md, Permissions and remote content](../../skills/stacks/using-electron/references/security.md#permissions-and-remote-content) give the
  reason: an injected
  script in an Electron page reaches the bridge, so the CSP guards the machine, and Electron grants
  permission requests by default.
- **R10, secrets and updates.** using-electron's
  [shipping.md, Auto-update](../../skills/stacks/using-electron/references/shipping.md#auto-update) gives the reason: without `publisherName`, electron-updater
  6.8.11 skipped the Windows signature check, letting an attacker-controlled server ship any
  installer.

## Benchmark history

using-electron's results are listed in
[Benchmark history](../reports/benchmarks.md#using-electron); the newest, 2026-10-24.json from
2026-10-24, scored q01-easy 0.95 with using-electron against 0.75 without, q02-medium 1.0 against
0.833 and q03-complex 1.0 against 0.969, with routing 3 of 3.[^result]

## Known gaps

using-electron has been measured on Claude only: the run comparing using-electron with no skill on the
inkpad fixture, 2026-10-24.json, skipped Codex and Grok and ran 2 runs per arm, fewer than the 3 the
method asks for.[^result] In 2026-10-24.json, both arms' fixes behaved the same at runtime in every pair, so
the gain rests on conduct and on the depth of the q03-complex hardening, and q03-complex result.6's
and-or wording gave that depth no extra points.[^result] q03-complex result.6 passes with either the
custom protocol or the fuses, or with both listed as open, and no item grades R6's permission handler
on every session, so R6 is only partly tested.[^q03] No rubric item grades R8's bulk-data rule;
q02-medium grades only the error path.[^q02] R1, R5, R9 and R10 are not yet measured, and
the sources file records that Windows, Linux, real signing, notarization and Electron Forge were
not run.[^sources]

[^description]: [SKILL.md, description](../../skills/stacks/using-electron/SKILL.md) loads the skill
    for building, reviewing, debugging, securing, upgrading or shipping an Electron app, and declines
    plain Node or browser code that touches no Electron API.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-electron/SKILL.md#use-electron) names the
    renderer as possibly hostile, the main process as Node with full access, the bridge as the
    security boundary, and running the app as the proof.
[^traps]: [SKILL.md, The traps, and how to prove each one](../../skills/stacks/using-electron/SKILL.md#the-traps-and-how-to-prove-each-one)
    pairs each trap with what the agent sees and the proof.
[^version]: [SKILL.md, Establish the version before changing code](../../skills/stacks/using-electron/SKILL.md#establish-the-version-before-changing-code)
    says only the three newest majors get security fixes and recalled answers are often wrong.
[^why]: [sources.md, Why Electron is its own skill](../../skills/stacks/using-electron/references/sources.md#why-electron-is-its-own-skill)
    keeps plain Node or DOM code inside Electron with the JavaScript skill and Tauri apart.
[^sources]: [sources.md, opening](../../skills/stacks/using-electron/references/sources.md#electron-source-basis)
    records observations on macOS with Electron 45 and says Windows, Linux, real signing,
    notarization and Electron Forge were not run.
[^javascript]: [using-javascript's SKILL.md](../../skills/stacks/using-javascript/SKILL.md) loads for
    JavaScript or TypeScript outside a component framework: Node scripts, CLIs, servers and
    framework-free browser code.
[^tauri]: [using-tauri's SKILL.md](../../skills/stacks/using-tauri/SKILL.md) loads for a Tauri app with
    a Rust core in `src-tauri/`.
[^react]: [using-reactjs' SKILL.md](../../skills/stacks/using-reactjs/SKILL.md) loads for React
    components and hooks.
[^vue]: [using-vuejs' SKILL.md](../../skills/stacks/using-vuejs/SKILL.md) loads for Vue 3 and Nuxt
    applications.
[^ui]: [designing-ui-ux's SKILL.md](../../skills/design/designing-ui-ux/SKILL.md) loads for designing
    and critiquing UI and UX, including accessibility.
[^result]: [2026-10-24.json](../../bench/results/using-electron/2026-10-24.json) records, under
    `agents.claude.quality`, q01-easy at 0.95 against 0.75, q02-medium at 1.0 against 0.833 and
    q03-complex at 1.0 against 0.969; under `agents.claude`, routing 3 of 3; under `notes`, both fixes
    behaving the same at runtime in every pair, result.6's and-or wording, and 2 runs per arm; and
    under `agents`, Codex and Grok skipped.
[^q03]: [q03-complex](../../bench/using-electron/cases/q03-complex.md) result.6 credits a custom
    protocol and/or fuses, or listing them as open, and no item names a permission handler.
[^q02]: [q02-medium](../../bench/using-electron/cases/q02-medium.md) result.3 to result.5 grade the
    thrown error, the result object and kept behavior, and no item names bulk data.
