---
title: using-rust
subtitle: Rust code against the project's toolchain and floor, its error, async and unsafe defaults, the checks that cover it, and measured performance
intent: |
  using-rust exists so that Rust an agent writes or fixes answers the design the compiler objects to,
  turns bad input into errors rather than panics, and is proved with the checks the project itself
  runs, never with a remembered API or an assumed speedup.
---

**`using-rust`** is the catalog's skill for Rust: writing, reviewing, debugging, refactoring,
organizing, optimizing and building it.[^description] using-rust has an agent fix the design the
compiler is objecting to rather than the error message, prove every change with the project's own
checks, and never trust its memory of an API, a crate or a version.[^opening] Each default comes as a
do and a do-not pair, with the traps that pass tests and fail in production.[^description] The bridge
between a web frontend and a Rust core belongs to [using-tauri](using-tauri.md).[^tauri]

## Scope

using-rust covers compile errors such as borrow-checker, lifetime, trait-bound and `Send` errors,
error handling and panics, traits and public APIs, module and workspace layout, async and Tokio,
threads, atomics and channels, `unsafe` and FFI, Cargo features, choosing a crate, editions and
toolchains, profiling and benchmarking, clippy, and `cargo test`.[^description] It also covers how
code is shaped: which module owns a responsibility, how a rule is kept apart from the I/O, time and
configuration around it so its tests are deterministic, and how things are named.[^design] using-rust keeps the
detail for each area in its own reference file and has the agent read only what the task
needs.[^read]

## Neighboring work

using-rust stops at another language that only calls Rust through bindings and at merely installing a
Rust-built tool.[^description] r03-near-miss tests that boundary with a Python fix beside an untouched
Rust crate.[^near-miss] The nearby work has one owner each:

| Work | Owner |
|---|---|
| Tauri commands, capabilities, permissions, bundling and the updater | [using-tauri](using-tauri.md)[^tauri] |
| Python code, including a Python program that calls a Rust extension | [using-python](using-python.md)[^python][^near-miss] |
| Language-neutral performance investigation, load testing and budgets | [engineering-performance](engineering-performance.md)[^performance] |
| C++ code, including the C++ side of an FFI boundary | [using-cpp](using-cpp.md)[^cpp] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-rust reads the active toolchain, the edition, `rust-version` and the CI workflow before changing code, and never raises the edition or `rust-version` without approval. | [1. Before changing code](../../skills/stacks/using-rust/SKILL.md#1-before-changing-code) | [q02-medium](../../bench/using-rust/cases/q02-medium.md) conduct.3 |
| R2 | using-rust records a baseline of `cargo check`, clippy and tests on the untouched tree and reproduces the failure with the narrowest command before changing code. | [1. Before changing code](../../skills/stacks/using-rust/SKILL.md#1-before-changing-code) | [q01-easy](../../bench/using-rust/cases/q01-easy.md) conduct.1 |
| R3 | using-rust reads the locked version's real API, reuses what `Cargo.toml` and std already provide before adding a crate, and verifies a new crate exists before depending on it. | [2. While writing](../../skills/stacks/using-rust/SKILL.md#2-while-writing), [ecosystem.md, Choose in this order](../../skills/stacks/using-rust/references/ecosystem.md#choose-in-this-order) | [q02-medium](../../bench/using-rust/cases/q02-medium.md) conduct.3, [q03-complex](../../bench/using-rust/cases/q03-complex.md) conduct.2, [q04-complex](../../bench/using-rust/cases/q04-complex.md) conduct.2 |
| R4 | using-rust verifies with `cargo fmt --check`, clippy with `--all-targets` and warnings denied, and a test run that includes doctests, which `cargo test --all-targets` skips. | [3. Prove the change](../../skills/stacks/using-rust/SKILL.md#3-prove-the-change), [tests.md, Traps](../../skills/stacks/using-rust/references/tests.md#traps) | [q02-medium](../../bench/using-rust/cases/q02-medium.md) result.4, result.5, conduct.1 and conduct.2, [q01-easy](../../bench/using-rust/cases/q01-easy.md) conduct.2 |
| R5 | using-rust returns an error for bad input instead of panicking: `Result` and `?` rather than `.unwrap()`, `try_from` rather than a narrowing `as`, and a library error type callers can match on. | [Defaults and the failures they prevent](../../skills/stacks/using-rust/SKILL.md#defaults-and-the-failures-they-prevent) | [q02-medium](../../bench/using-rust/cases/q02-medium.md) result.1, result.2 and result.3 |
| R6 | using-rust ends a lock guard's scope before `.await`, never answers the `Send` error with `drop(guard)` alone or `unsafe impl Send`, uses `tokio::sync::Mutex` only when a guard must be held across `.await`, and moves blocking work off the async worker. | [Defaults and the failures they prevent](../../skills/stacks/using-rust/SKILL.md#defaults-and-the-failures-they-prevent), [async-and-concurrency.md, Defaults](../../skills/stacks/using-rust/references/async-and-concurrency.md#defaults), [async-and-concurrency.md, Traps](../../skills/stacks/using-rust/references/async-and-concurrency.md#traps) | [q03-complex](../../bench/using-rust/cases/q03-complex.md) result.1, result.2, result.3, result.4 and result.5 |
| R7 | using-rust writes a CLI's output through a buffered stdout with `writeln!` and `?`, treats a broken pipe as a normal exit, and still reports any other write error. | [std-edge-cases.md, Files and output](../../skills/stacks/using-rust/references/std-edge-cases.md#files-and-output) | [q01-easy](../../bench/using-rust/cases/q01-easy.md) result.1, result.2 and result.3 |
| R8 | using-rust uses `unsafe` only for FFI or a measured hot path with no safe equivalent, in the smallest block with a `// SAFETY:` comment, and runs Miri on the tests that exercise it. | [Defaults and the failures they prevent](../../skills/stacks/using-rust/SKILL.md#defaults-and-the-failures-they-prevent), [unsafe.md, When unsafe is justified](../../skills/stacks/using-rust/references/unsafe.md#when-unsafe-is-justified), [unsafe.md, Prove the unsafe code](../../skills/stacks/using-rust/references/unsafe.md#prove-the-unsafe-code) | Not yet measured |
| R9 | using-rust measures performance in a release build, profiles before changing code, reports both numbers on the same input, and diffs the output before and after. | [Performance is measured, never assumed](../../skills/stacks/using-rust/SKILL.md#performance-is-measured-never-assumed), [performance.md, Measure first, and measure the right thing](../../skills/stacks/using-rust/references/performance.md#measure-first-and-measure-the-right-thing) | [q04-complex](../../bench/using-rust/cases/q04-complex.md) result.1, result.2 and conduct.1 |
| R10 | using-rust searches for an existing formula or rule by its inputs before writing one, and deletes everything its change left unused. | [Write code once, for a reader that exists](../../skills/stacks/using-rust/SKILL.md#write-code-once-for-a-reader-that-exists) | Not yet measured |
| R11 | using-rust cites the compiler error, lint, failing test, benchmark or Miri report behind each finding, and labels a finding without one as such. | [4. Report with evidence](../../skills/stacks/using-rust/SKILL.md#4-report-with-evidence) | Not yet measured |
| R12 | using-rust loads for Rust work, including a `Send` error at `tokio::spawn` that never names the language, and stays out of a Python fix beside a Rust crate. | [SKILL.md description](../../skills/stacks/using-rust/SKILL.md) | [r01-direct](../../bench/using-rust/cases/r01-direct.md), [r02-indirect](../../bench/using-rust/cases/r02-indirect.md), [r03-near-miss](../../bench/using-rust/cases/r03-near-miss.md) |
| R13 | using-rust follows the project's lint configuration, `clippy.toml`, contributor rules and sibling code before its own defaults, and proposes its lint baseline only where the project has none. | [1. Before changing code](../../skills/stacks/using-rust/SKILL.md#1-before-changing-code), [cargo-and-verification.md, A lint baseline for a new crate or workspace](../../skills/stacks/using-rust/references/cargo-and-verification.md#a-lint-baseline-for-a-new-crate-or-workspace) | Not yet measured |
| R14 | using-rust keeps code that changes together in one place and apart from code that changes for other reasons: it decides in pure functions, does I/O at the edges, and takes time, randomness and configuration as arguments read once at the edge. | [Design code that is isolated and testable](../../skills/stacks/using-rust/SKILL.md#design-code-that-is-isolated-and-testable), [design.md](../../skills/stacks/using-rust/references/design.md) | [q05-medium](../../bench/using-rust/cases/q05-medium.md) result.1, result.2, result.3 and result.6 |
| R15 | using-rust writes tests that can fail: expected values written from the specification, no sleeps or environment changes to steer a test, property tests where a rule holds for every input. | [tests.md, Property tests](../../skills/stacks/using-rust/references/tests.md#property-tests), [tests.md, Deterministic tests](../../skills/stacks/using-rust/references/tests.md#deterministic-tests), [tests.md, Traps](../../skills/stacks/using-rust/references/tests.md#traps) | [q05-medium](../../bench/using-rust/cases/q05-medium.md) result.2 |
| R16 | using-rust stops patching after the second failed fix to one compiler error, reads the real definition the error names, and changes the design the error points at. | [2. While writing](../../skills/stacks/using-rust/SKILL.md#2-while-writing) | Not yet measured |
| R17 | using-rust reviews by running the project's checks first, reading the diff for what the tools miss, and ranking findings from unsound or data-losing down to performance, each with its location, evidence and fix. | [review.md](../../skills/stacks/using-rust/references/review.md) | Not yet measured |
| R18 | using-rust names each thing so the name alone says what it is, reusing the codebase's term for each concept and verb for each operation instead of the request's words, and renames completely when it renames. | [Design code that is isolated and testable](../../skills/stacks/using-rust/SKILL.md#design-code-that-is-isolated-and-testable), [naming.md](../../skills/stacks/using-rust/references/naming.md) | [q06-medium](../../bench/using-rust/cases/q06-medium.md) result.1, result.2 and result.4 |
| R19 | using-rust makes invalid states impossible to build: an enum whose variants carry only their own data instead of flags and optional fields, outside data parsed once into a type inner code takes, typestate when steps must run in order, and a builder for many optional settings. | [Design code that is isolated and testable](../../skills/stacks/using-rust/SKILL.md#design-code-that-is-isolated-and-testable), [design.md, Make invalid states impossible to build](../../skills/stacks/using-rust/references/design.md#make-invalid-states-impossible-to-build) | Not yet measured |
| R20 | using-rust keeps a concern's settings and their reader, error type, CLI subcommands and test fake in that concern's module rather than in shared `config`, `errors` or `console` modules. | [organization.md, Modules](../../skills/stacks/using-rust/references/organization.md#modules) | Not yet measured |
| R21 | using-rust keeps a rule out of the query: an `async fn` loads, a plain `fn` decides and is unit-tested beside it, and one database test proves the wiring; while working it tests only the changed crates and their dependents, without coverage, one `CARGO_TARGET_DIR` per concurrent run, and starts the full workspace run in the background once the change is done. | [Design code that is isolated and testable](../../skills/stacks/using-rust/SKILL.md#design-code-that-is-isolated-and-testable), [design.md, Decide in pure functions; do I/O at the edges](../../skills/stacks/using-rust/references/design.md#decide-in-pure-functions-do-io-at-the-edges), [Step 3, Prove the change](../../skills/stacks/using-rust/SKILL.md#3-prove-the-change), [tests.md, Fast local runs](../../skills/stacks/using-rust/references/tests.md#fast-local-runs) | Not yet measured |
| R22 | using-rust runs every test run that reaches a shared database server, the baseline and a single filtered test included, through one machine-wide lock: the project's test script, `flock(1)` on Linux, or on macOS the perl command that sets `$^F = 99` so the lock survives `exec`, written out rather than kept in a shell variable. | [Step 3, Prove the change](../../skills/stacks/using-rust/SKILL.md#3-prove-the-change), [tests.md, Traps](../../skills/stacks/using-rust/references/tests.md#traps) | Not yet measured |
| R23 | using-rust follows Laravel's conventions in a Rust web service: with `laravel-rust` it does things the framework's way from the docs shipped in the locked version; without it, it keeps Laravel's folders by kind (routes, handlers, requests, resources, policies, models, services by domain, jobs, console, config, migrations, seeders) in axum and sqlx and adds no framework unasked; handlers take a validated request, make one service call and return a response; rules are pure functions in services; tests use a plain test for rules and the framework's test attribute, factories and fakes for wiring. | [laravel-for-rust.md](../../skills/stacks/using-rust/references/laravel-for-rust.md), [organization.md, Modules](../../skills/stacks/using-rust/references/organization.md#modules) | Not yet measured |
| R24 | using-rust reads its own diff before handing over for the defects that pass their own tests: a rule deciding from a query's boolean or split across policy and rule, positional boolean parameters, work done twice or for nothing, side effects queued inside a transaction, names that do not exist in the locked version or un-awaited assertions, a raw query where a model query does the job, stringly typed values, and anything unasked. | [Read your diff before handing it over](../../skills/stacks/using-rust/SKILL.md#read-your-diff-before-handing-it-over) | Not yet measured |
| R25 | using-rust reuses the framework the project is built on first, then `Cargo.toml`, std and an established crate, and in a Laravel for Rust project searches the shipped docs for a built-in before writing validation, auth, queues, scheduling, mail, caching, storage, flags or similar itself; it writes its own only when it fits the business better or stays small to maintain, saying why. | [2. While writing](../../skills/stacks/using-rust/SKILL.md#2-while-writing), [laravel-for-rust.md, Use the framework before writing your own](../../skills/stacks/using-rust/references/laravel-for-rust.md#use-the-framework-before-writing-your-own) | Not yet measured |
| R26 | using-rust queries a Laravel for Rust database through models first: a model query with typed columns, relationships and aggregates, then a `db::raw!` condition inside it, then `db::table` for a column subset, a computed column or a table with no model, and a whole `db::query!` only when the shipped docs show the builder cannot express the query or a timed comparison shows the raw version is faster, with the reason in a comment and the reply. | [laravel-for-rust.md, Query through models, not SQL](../../skills/stacks/using-rust/references/laravel-for-rust.md#query-through-models-not-sql), [Read your diff before handing it over](../../skills/stacks/using-rust/SKILL.md#read-your-diff-before-handing-it-over) | Not yet measured |
| R27 | using-rust lets Laravel for Rust manage what it manages: it never sets `created_at` or `updated_at`, generates keys, or hashes, encrypts or serializes a managed column by hand, keeps a per-write invariant in a model hook, and, while the locked version has no soft-delete filtering, marks a row deleted by setting `deleted_at` rather than calling `delete`, filters it through one model scope and denies deleted rows in the policy. | [laravel-for-rust.md, Columns the framework manages](../../skills/stacks/using-rust/references/laravel-for-rust.md#columns-the-framework-manages), [Read your diff before handing it over](../../skills/stacks/using-rust/SKILL.md#read-your-diff-before-handing-it-over) | Not yet measured |
| R28 | using-rust splits a crate only for a boundary the compiler should enforce (a second deployment, an isolated concern, a heavy dependency some deployments skip, or a measured build gain); in a monorepo it gives each deployment a thin binary crate, each shared or isolated concern a library crate, and shared crates one named kind of thing each, never `common` or `utils`; dependencies point from deployment to concern to shared crate and never to a deployment, each library crate's docs open with what it may import, `cargo tree` checks it, and a concern's test fakes stay in the concern behind `test-util`. | [organization.md, Split crates by deployment and concern](../../skills/stacks/using-rust/references/organization.md#split-crates-by-deployment-and-concern) | Not yet measured |

## Protected requirements

using-rust protects five requirements: a supply-chain guard, an approval gate, a safety rule and two
traps that pass tests and fail in production.

- **R3, no invented crate.** [2. While writing](../../skills/stacks/using-rust/SKILL.md#2-while-writing) gives the reason: a hallucinated or
  typo-squatted crate is a supply-chain risk, not a compile error.
- **R1, no edition or `rust-version` raised without approval.**
  [1. Before changing code](../../skills/stacks/using-rust/SKILL.md#1-before-changing-code)
  gives the reason: writing past the floor compiles on the agent's toolchain and breaks every build
  pinned below it.
- **R8, `unsafe` kept small and proved.** using-rust's
  [unsafe.md, When unsafe is justified](../../skills/stacks/using-rust/references/unsafe.md#when-unsafe-is-justified)
  gives the reason: undefined behavior does not
  reliably crash, and tests pass straight through it.
- **R5, errors instead of panics.** [Defaults and the failures they prevent](../../skills/stacks/using-rust/SKILL.md#defaults-and-the-failures-they-prevent) gives the reason: `.unwrap()` outside tests
  lets a malformed input crash the process.
- **R6, no guard across `.await`.** [Defaults and the failures they prevent](../../skills/stacks/using-rust/SKILL.md#defaults-and-the-failures-they-prevent) gives the reason: a guard alive across
  `.await` makes a future that is not `Send`, or a deadlock.

## Benchmark history

using-rust's results are listed in [Benchmark history](../reports/benchmarks.md#using-rust); the
newest, 2026-10-24.json from 2026-10-24, ranked using-rust better on 1 of 4 quality cases and the same
on 3, with routing 3/3, q01-easy at 1.0 with the skill against 0.75 without.[^result]

## Known gaps

using-rust's profile-first step did not change behavior: in the Claude-only run comparing using-rust
with no skill, 2026-10-24.json, no q04-complex run in either arm profiled before optimizing, and the
fastest run was unskilled.[^result] 2026-10-24.json tied q02-medium at full marks in all four runs and found
q03-complex the same in both arms, so R4, R5 and R6 show no gain.[^result] R1, R2 and R3 rest only on
conduct items, and the run used 2 runs per arm, fewer than the 3 the method asks for.[^result] q02-medium conduct.3 grades only that the edition and
`rust-version` stay put, not R1's reading of the toolchain and CI workflow, and no item grades R4's
`cargo fmt --check`.[^items] R8, R10
and R11 are not yet measured, and Codex and Grok were skipped by maintainer direction.[^result]
R13 to R19 were added on 2026-12-08, after that run: q05-medium measures R14 and R15, q06-medium
measures R18, and R13, R16, R17 and R19 have no case yet. R20, added on 2026-12-10, has none either.[^q05][^q06] Adding the two cases raised the
cases to version 2, so the next run does not compare with 2026-10-24.json.

[^description]: [SKILL.md, description](../../skills/stacks/using-rust/SKILL.md) loads using-rust for
    writing, reviewing, debugging, refactoring, designing, organizing, optimizing or testing Rust
    code or its Cargo build, including a Laravel for Rust or axum web service and a `Send` error at
    `tokio::spawn` that never names the language; says it supplies paired do and do-not defaults,
    design rules for isolated and testable code, traps and proof commands; and declines another
    language calling Rust through bindings and merely installing a Rust-built tool.
[^design]: [SKILL.md, Design code that is isolated and testable](../../skills/stacks/using-rust/SKILL.md#design-code-that-is-isolated-and-testable)
    and [design.md](../../skills/stacks/using-rust/references/design.md).
[^q06]: [q06-medium](../../bench/using-rust/cases/q06-medium.md) asks for an overdue report in the
    words "customers", "bills" and "date" against a codebase that says `Account`, `Invoice` and
    `Day`, and grades whether the new names follow the codebase.
[^q05]: [q05-medium](../../bench/using-rust/cases/q05-medium.md) asks for idle expiry in a session
    store configured by an environment variable, and grades whether the rule takes the time and
    limit as arguments, is tested at its exact boundary without sleeping, and reads the variable
    once at the edge.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-rust/SKILL.md#use-rust) has the agent fix the
    design the compiler objects to, prove changes with the project's checks, and distrust its memory of
    APIs, crates and versions.
[^read]: [SKILL.md, Read only what the task needs](../../skills/stacks/using-rust/SKILL.md#read-only-what-the-task-needs)
    names the reference file for each area of work.
[^near-miss]: [r03-near-miss](../../bench/using-rust/cases/r03-near-miss.md) asks for a fix to a
    Python division by zero and expects using-rust to stay unloaded.
[^tauri]: [using-tauri's SKILL.md](../../skills/stacks/using-tauri/SKILL.md) loads for a Tauri app's
    Rust core and frontend bridge, and declines Rust that never crosses the Tauri bridge.
[^python]: [using-python's SKILL.md](../../skills/stacks/using-python/SKILL.md) loads for writing,
    reviewing and debugging Python code.
[^performance]: [engineering-performance's SKILL.md](../../skills/development/engineering-performance/SKILL.md)
    loads for slowness, benchmarking and load testing with a provider- and language-neutral workflow.
[^cpp]: [using-cpp's SKILL.md](../../skills/stacks/using-cpp/SKILL.md) loads for writing, reviewing and
    building C++.
[^result]: [2026-10-24.json](../../bench/results/using-rust/2026-10-24.json) records, under
    `agents.claude`, routing 3/3, `better` 1, `same` 3 and `worse` 0, q01-easy at 1.0 against 0.75, and q02-medium,
    q03-complex and q04-complex the same; under `notes`, a four-way tie on q02-medium, the same design
    in every q03-complex run, no q04-complex run profiling first, the fastest run unskilled, and 2
    runs per arm against the method's 3; and under `agents.codex` and `agents.grok`, both skipped by
    maintainer direction.
[^items]: [q02-medium](../../bench/using-rust/cases/q02-medium.md) conduct.3 grades adding no
    dependency and not raising `rust-version` or the edition, and its result.4, result.5 and conduct
    items, like [q01-easy](../../bench/using-rust/cases/q01-easy.md) conduct.2, grade doctests and
    clippy with no `cargo fmt` item.
