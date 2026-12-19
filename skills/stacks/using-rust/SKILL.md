---
name: using-rust
description: Use when writing, reviewing, debugging, refactoring, designing, organizing, optimizing or testing Rust code or its Cargo build, including a Laravel for Rust or axum web service and errors that never name the language, such as a borrow-checker, lifetime or `Send` error at `tokio::spawn`. It supplies Rust defaults with paired do and do-not examples, design and naming rules for isolated, testable code, production traps, version-aware checks and the commands that prove a change. Do not use for another language that only calls Rust through bindings, or for merely installing a Rust-built tool.
---

# Use Rust

Fix the design the compiler objects to, not the error message. Prove every change with the checks
the project runs. Never trust your memory of an API, a crate or a version.

## 1. Before changing code

```sh
rustup show                                    # active toolchain, and which file pinned it
cargo metadata --no-deps --format-version 1    # members, edition, rust-version, features
```

- **Read the floor.** The edition and `rust-version` decide which syntax and std APIs exist; code
  past the floor compiles for you and breaks for everyone pinned below it. Never raise either
  without approval. Unsure a feature is allowed: [editions and versions](references/editions-and-versions.md).
- **Read what the project decided:** the CI workflow (it defines green), `[lints]` and
  `clippy.toml` (a `disallowed-methods` entry names the replacement to call), `rustfmt.toml`,
  `deny.toml`, `AGENTS.md` or `CONTRIBUTING.md`, and how sibling code does the same job. Follow it
  over this skill's defaults; only the traps and safety rules here apply everywhere. Say in your
  reply where the project's rules overrode a default here.
- **Record a baseline:** `cargo check`, clippy and the tests on the untouched tree, and the failure
  reproduced with the narrowest command (`cargo test -p <crate> <test_name>`). Without it, "it was
  already failing" is a guess.

## 2. While writing

- **Read the real API** of the locked version, under `$CARGO_HOME/registry/src` or with
  `cargo doc -p <crate>`, never from memory.
- **Reuse before adding:** the framework the project is built on first, then what `Cargo.toml`
  already has, then std, then the established crate in [ecosystem](references/ecosystem.md). Write
  your own only when it fits the business better than a crate, or stays small to maintain. A
  hand-written parser, date calculation, retry loop or secret comparison repeats bugs those crates
  fixed. Check a new crate exists with `cargo info`: a recalled name may not exist, and a squatter
  may have registered it, which is a supply-chain risk.
- **Stop after the second failed fix to one compiler error.** Each `clone`, lifetime, `'static` or
  `Box` moves the error elsewhere. Read the whole message and its `help:` lines, then the real
  definition it names (E0599 often means a trait not in scope or a bound not met, and sometimes a
  method recalled from another version), and change the design.

### Design code that is isolated and testable

A rule that reads the clock, the environment or the database mid-way can be tested only by
sleeping or standing up the world, so its edge cases go untested.

- **Keep together what changes together; keep apart what changes for different reasons.** A
  module owns one responsibility, never one kind of item (`utils.rs`, `models.rs`; a crate-level
  `error.rs` is the exception, and a web service keeps Laravel's folders by kind, grouped by
  domain inside: [Laravel for Rust](references/laravel-for-rust.md)). Parsing, deciding, storing and presenting are separate functions:
  decide in pure functions with one job each, tested beside them, and do I/O at the edges. The
  database stores state and never holds the rule: an `async fn` loads rows, passes them to a plain
  `fn` that decides, then writes, and one database test proves that wiring. Pass the facts, not a
  verdict: `last_failed_payment: Option<DateTime<Utc>>`, not `had_recent_failure: bool`, because
  the boolean moves the rule's window into the SQL, where only a database test reaches it.
- **Make invalid states impossible to build:** an enum whose variants carry only their own data
  instead of flags that exclude each other (a lone, independent yes or no stays a `bool`); outside
  data parsed once into a type (`Email`, `Cents`) that inner code takes; typestate when steps must
  run in order.
- **Pass in time, randomness and configuration,** read once at the edge.
- **Take the narrowest input:** `&[Order]`, `impl Write`, not `&mut App`.
- **Add a trait only at a real boundary,** tested with an in-memory fake, never a mock per struct.
- **Reuse the codebase's own term for each concept and verb for each operation;** search before
  naming. A synonym makes every later search for the concept miss.

Examples and Clippy enforcement: [design](references/design.md). Names: [naming](references/naming.md).

### Write code once, for a reader that exists

Every copy is a place the next fix misses, and the compiler does not report copies, so search
before writing and delete what your change leaves unused.

- **Search for a formula, threshold, lookup or list of cases by its inputs** before writing one; a
  copy has another name or none. Found, call it; not found, give it one home beside its inputs.
- **Never copy a function to change one value;** take the difference as a parameter. Copies that
  already disagree are a bug: decide which is right and prove it with a test.
- **A view, tool or test helper calls the model's rule;** it never keeps its own copy.
- **Add an output in the same change as its reader.** A field, variant or parameter nothing reads
  is dead on arrival; a parameter every caller passes the same value is a constant.
- **A comment names only what exists in this repository:** no task id, no outside document.
- **Leave nothing your change made unused.** Delete the replaced code, then every helper, test,
  asset, configuration key, string and dependency only it used. List what was already unused for
  the owner instead of deleting it. Before finishing, read your diff: every new name has a reader.

Two or three repeated lines are not duplication. The compiler never reports an unused `pub` item
of a library: make it `pub(crate)` and the warning returns.


## 3. Prove the change

```sh
cargo fmt --all --check
cargo clippy --workspace --all-targets --all-features -- -D warnings
cargo test --workspace --all-features
```

Use CI's scope and flags where it defines them. While working, test only the changed crate and
its dependents, without coverage, and start the full workspace run in the background
once the change is done: [tests](references/tests.md) has the fast loop. Five traps hide a failure:

- Clippy without `--all-targets` skips `#[cfg(test)]` code, `tests/`, benches and examples.
- `cargo test --all-targets` and nextest skip doctests; add `cargo test --doc`.
- Features unify across a workspace, so a crate can pass under `--workspace` and fail alone. Check
  each publishable crate with `-p`, and with `--no-default-features` when it has features.
- "Blocking waiting for file lock" is another build, often the editor's, not a hang. Wait, or give
  a parallel job its own `CARGO_TARGET_DIR`.
- Tests that create databases on a shared server, such as `#[sqlx::test]`, destroy each other
  when two runs overlap. Run every one through the machine-wide lock in
  [tests](references/tests.md), the baseline included.

Workspaces, features, the lockfile, lint baselines and CI: [Cargo and verification](references/cargo-and-verification.md).

### Read your diff before handing it over

The compiler and the change's own tests pass each of these, so read the diff for them.

- **A rule decides from facts,** whole: no `bool` a query computed, no half of the check in a
  policy and half in the rule, no positional `bool` parameters (take an enum or a struct).
- **No work done twice or for nothing:** a file parsed twice to feed a pure function, a query run
  for a case that never uses its answer.
- **Side effects after the commit:** without a framework that defers them, a job, mail or event
  queued inside a transaction can run against rows that roll back. Laravel for Rust holds jobs,
  mail, notifications and events until the commit and drops them on rollback, so dispatch them
  inside the transaction, except `dispatch_sync` and `at_dispatch` listeners, which run at once.
- **Every name exists in the locked version:** `cargo check --all-targets` compiles the tests too,
  and every async assertion is awaited.
- **In Laravel for Rust, queries go through models:** no `db::query!` where a model query or
  `db::table` does the job, and no `db::table` where a model query does; a raw query left in says
  why.
- **In Laravel for Rust, managed columns are left to the framework:** no `updated_at`, generated
  key or password hash set by hand.
- **Values carry their meaning in types:** an enum for a currency or a rejection reason, not a
  `String` compared in several places.
- **Nothing unasked:** no extra outputs, rejections, commands or helpers the task did not name.

## 4. Report with evidence

Cite the compiler error, lint, failing test, benchmark or Miri report behind each finding; a
finding without one goes last, labeled as a suspicion.

## Defaults and the failures they prevent

| Prefer | Avoid | Failure prevented |
|---|---|---|
| Shorten the borrow, split the struct, `mem::take`, indices instead of references | `.clone()`, `Rc<RefCell<_>>`, `Arc<Mutex<_>>` added to silence the borrow checker | copies hiding a design error; `RefCell` turning a compile error into a runtime panic |
| Structs that own their data | lifetime parameters added to fix a borrow error | `'a` spreading through every type |
| `Result` and `?`; `expect("why this cannot fail")` only for an invariant | `.unwrap()` outside tests and prototypes | a malformed input crashing the process |
| A library's own error enum (`Send + Sync + 'static`) | `anyhow` or `Box<dyn Error>` in a library's public API | callers unable to match on failure kinds |
| `T::try_from(x)?`, `checked_*` or `saturating_*` | `as` for narrowing; arithmetic that overflows | silent truncation; overflow that panics in debug and wraps in release |
| Iterators: `iter()`, `zip`, `enumerate`, `windows`, `chunks` | `for i in 0..v.len()` indexing `v[i]` | off-by-one panics |
| An exhaustive `match` | a `_` arm on an enum you own | a new variant compiling with no handling |
| `let _guard = lock()`; `?` on a fallible call | `let _ = lock()` or `let _ = fallible()` | the guard dropping at once; an error discarded |
| Fix the code; `#[expect(lint, reason = "...")]` when a lint is wrong here | a bare `#[allow]` | a suppression that outlives its reason |
| End a lock guard's **scope** before `.await` | a guard alive across `.await`, or `drop(guard)` as the fix | a future that is not `Send`, or a deadlock |
| No `unsafe`; when needed, the smallest block with a `// SAFETY:` comment | `unsafe` to satisfy the compiler, `transmute`, `static mut` | undefined behavior that tests pass straight through |
| Enums or traits, plain data, `Option` | inheritance through `Deref`, a getter and setter per field, null-like sentinels | another language's shape leaking the whole parent API |

## Traps that pass tests and fail in production

| Trap | Failure | Instead |
|---|---|---|
| `.unwrap()` on configuration or any reloaded input "we generate ourselves" | one bad push panics every instance at once | return an error, keep serving the last good version |
| `lock().unwrap()` in a long-running service | after one panic under the lock, every later request panics | `unwrap_or_else(PoisonError::into_inner)` where the data stays valid, or `parking_lot` |
| `sort_by(\|a, b\| a.partial_cmp(b).unwrap_or(Equal))` on floats | panics since 1.81, or silently misorders | `sort_by(f64::total_cmp)` |
| a hand-written `Ord` beside a derived `PartialOrd` | `sort()` and `BTreeSet` disagree on order | derive both, or `partial_cmp` returns `Some(self.cmp(other))` |
| `while let Some(x) = queue.lock().unwrap().pop()`, or `match` on a locked value | the guard lives for the whole body; a second lock inside deadlocks | take the value in its own `let`, then branch |
| `Ordering::Relaxed` on the flag that publishes data | readers see the flag and stale data on ARM; x86 tests pass | `Release` to set, `Acquire` to read |
| `#[tokio::test]` for concurrent code | the single-threaded default hides races | `#[tokio::test(flavor = "multi_thread")]` |
| `select!` on a pinned future while another arm awaits | hangs forever under load | spawn it and select on the `JoinHandle` |
| `unbounded_channel` with a slow consumer | memory grows until the process is killed | a bounded channel |
| `process::exit` after writing through a `BufWriter` | the file is empty | return an `ExitCode` from `main`, or flush first |
| `Vec::with_capacity(n)` with `n` read from input | an abort `catch_unwind` cannot catch | check `n` against the bytes present |
| a `u64` ID sent as a JSON number to a browser | IDs above 2^53 change | serialize IDs as strings |

The references below hold the rest, each with its reproduction.

## Performance is measured, never assumed

Release build, a profile naming the hot function, a `black_box`ed benchmark against a saved
baseline, one change at a time, both numbers reported, the output diffed. Measure these too, since
each can gain nothing or slow the code down: `sort_unstable` on nearly sorted data, `par_iter` on
small inputs, thin LTO, `target-cpu=native` on Apple Silicon. Read
[performance](references/performance.md) before claiming a speedup.

## Read only what the task needs

| The task touches | Read |
|---|---|
| modules, functions, types and states, I/O seams | [design](references/design.md) |
| naming or renaming anything | [naming](references/naming.md) |
| code for a default above, as a do and do-not pair | [idioms](references/idioms.md), with the rule's own reference |
| text, paths, files, stdout, child processes, floats, collections, time, outside data | [std edge cases](references/std-edge-cases.md) |
| a job a crate may already solve, or an old crate to replace | [ecosystem](references/ecosystem.md) |
| borrows, lifetimes, error types, traits, public API | [ownership, errors and APIs](references/ownership-errors-and-apis.md) |
| a new module, crate, workspace member, binary or feature; splitting crates by deployment or concern; shared crates; build shape | [organization](references/organization.md) |
| a web service's routes, handlers, validation, models, queries, jobs or tests; `laravel-rust` in `Cargo.toml` | [Laravel for Rust](references/laravel-for-rust.md) |
| async, Tokio, threads, locks, atomics, channels | [async and concurrency](references/async-and-concurrency.md) |
| `unsafe`, FFI, raw pointers, `Send`/`Sync` impls | [unsafe](references/unsafe.md) |
| speed, profiling, benchmarks, release profile, slow builds | [performance](references/performance.md) |
| writing, repairing or choosing tests, property tests, slow tests or builds of tests | [tests](references/tests.md) |
| reviewing a diff or a crate | [review](references/review.md) |
| auditing a claim in this skill | [sources](references/sources.md) |
