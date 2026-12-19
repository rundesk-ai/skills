# Tests

Read this when writing or repairing Rust tests, when a test is flaky or slow, or when deciding
what proves a change.

## Where tests go

- **`tests/` proves wiring, not rules.** Tests there start the app, a database or a process, so
  keep them to one per route or command path plus what only the database decides (SQL,
  constraints, locks, plans). Every edge of a rule is a unit test beside it, with no database.
- **Each file in `tests/` compiles as its own crate and binary**, so many files multiply link time;
  one `tests/<name>/main.rs` with modules is faster. On macOS it is far worse: the system scans
  every freshly linked executable on its first run, and an edit relinks every test binary. With 42
  test files, an edit plus one test took 97 s, about 72 s of it the scan; merged into one crate
  plus one acceptance crate, 14 s. Adding the terminal or agent app under System Settings ›
  Privacy & Security › Developer Tools exempts what it starts (a 67 MB test binary's first start
  went from 0.40 s to 0.01 s); `spctl developer-mode enable-terminal` shows the pane, and the app
  needs a relaunch. That is the owner's machine setting: suggest it, never change it.
  The same layout keeps CI's disk: 130 per-file binaries built under coverage took 21.6 GB and
  ran a runner out of space, losing the job's log; 4, one per crate, took 0.84 GB.
  A binary-only crate cannot be tested by import: move its logic into `lib.rs`. Helpers that
  `tests/` needs from the crate: see the `test-util` feature in [organization](organization.md).
- **Merging files into one test crate.** Set `autotests = false` and declare the crate with
  `[[test]] name = "<name>" path = "tests/<name>/main.rs"`, each old file a `mod` in `main.rs`.
  `autotests = false` silently drops any file nobody declares: one folder of 116 tests went
  unrun. Add a test in `main.rs` that lists `tests/` and fails on a `.rs` file or a folder with a
  `main.rs` that has no `mod` line. Then fix what the merge moves: a test that reruns itself with
  `--exact NAME` needs the module prefix, a name built from a function's Rust path gains the
  binary's name, a `#[path]` helper loaded from several files is declared once at the root
  ("file loaded as a module multiple times"), and an `allow(dead_code)` whose reason was "each
  binary uses part" now hides code that is really dead.
- **Doctests** run only for library targets, and only under plain `cargo test` or `cargo test --doc`.
  Mark an example `no_run` when it must compile but not execute, and give `ignore` a reason.

## Fast local runs

- **Keep coverage out of the working loop.** An incremental `cargo-llvm-cov` build of one changed
  crate took 21.6 s, a plain one 2.4 s, because instrumentation relinks every test binary. Run
  `cargo nextest run -p <crate>` (or `cargo test -p`) while working, through the project's test
  script when it has one, pass a filter after `--`, and run coverage in the full gate.
- **Select the changed crates and their dependents.** A quick check that tests only the crates
  holding changed files passes a broken shared crate whose callers live elsewhere. Add every
  crate that depends on them, from `cargo metadata`. With `-p`, a coverage report also holds only
  the selected packages, so a changed file in another crate goes unmeasured, not covered.
- **One `CARGO_TARGET_DIR` per agent.** Runs sharing a target directory delete each other's test
  binaries and `.profraw` files mid-run and fail falsely. Use a separate directory per concurrent
  run; a shared compiler cache such as `sccache` keeps the cold build short (clippy 32 s, a
  coverage build 77 s, on a 16-core machine).
- **Threads past one per core did not help** where measured: nextest at 16, 32 and 48 threads on 16
  cores all took 25–28 s. Measure before raising them. On a 2-vCPU CI runner, summed test time over
  wall time was 2.0: CPU-bound.
- **Test settings, not production ones.** A test app left at production's bcrypt cost of 12 in a
  debug build took one crate's 184 tests 14.2 s; cost 4 took 1.9 s.
- **Run a slow group on demand.** Tests that need an extra server, or prove a one-time job, can
  leave the default run with `default-filter = "not (package(x) & test(/^group::/))"` in
  `[profile.default]`, which every other profile inherits, and run under
  `[profile.<group>] default-filter = "package(x) & test(/^group::/)"`. Whether such tests may
  leave the gate is the owner's decision, and the code they cover is then outside the coverage
  gate: record the reason.
- **Profile the database before tuning the queries.** Slow database tests that created and dropped
  a database each were waiting on checkpoints and WAL writes, not their queries.

## Property tests

An example test checks the inputs someone thought of. A property test, with `proptest` (or
`quickcheck` where the project has it), generates hundreds of inputs and shrinks a failure to the
smallest one. Write one where a rule holds for every input:

- **Round trips:** `parse(&format(x)) == x` for an encoder and decoder, a serializer, a parser and
  printer.
- **Invariants:** the output of a sort is ordered and has the same length; a normalized path has no
  `..`; a balance never goes negative.
- **An oracle:** the fast version agrees with a slow, obviously correct one.
- **No panic:** any string fed to a parser returns `Ok` or `Err`, never a panic.

```rust
use proptest::prelude::*;

proptest! {
    #[test]
    fn rgb_round_trips(r: u8, g: u8, b: u8) {
        let text = format!("{r},{g},{b}");
        prop_assert_eq!(parse_rgb(&text), Ok(Rgb(r, g, b)));
    }

    #[test]
    fn parse_never_panics(s in any::<String>()) {
        let _ = parse_rgb(&s);
    }
}
```

proptest writes each shrunk failure to `proptest-regressions/`, and reruns it first on every later
run. Commit that directory, so a fixed failure stays tested. Keep the default case count in CI; a
slow property is a sign the code under test needs a smaller input type.

## Deterministic tests

A test that reads the clock, a random generator, the environment or a `HashMap`'s order passes or
fails by chance, and one that needs a `sleep` is waiting for something it should be told. Pass
those values in, as [design](design.md) shows, and assert on exact values.

## Traps

**`#[should_panic]` without `expected`.** It passes on *any* panic, including an index out of bounds
before the code under test runs. Always write `#[should_panic(expected = "...")]`, or better, return
a `Result` and assert on the error.

**A test that cannot fail.** Tests written for your own code tend to assert what the code does
rather than what it should do: a value read straight back after setting it, an expected value
computed by calling the function under test, or a mock that returns the answer the test then
checks. Each passes against a broken implementation. Write the expected value by hand from the
specification, and check the test fails when the behavior is broken: invert the condition and run it.

**Shared state.** Tests in one binary run in parallel threads. Environment variables, the working
directory, fixed ports and fixed file paths make them order-dependent. `-- --test-threads=1` confirms
the diagnosis; the fix is a temporary directory, an ephemeral port, or passing configuration in.

**Snapshot tests.** With `insta`, review every changed snapshot (`cargo insta review`) instead of
accepting them wholesale. Accepting blindly turns a regression into the new expected output.

**Output a test cannot see.** Test capture intercepts `println!` and `eprintln!` only: a
`writeln!(io::stdout())` or a child process writes straight to the terminal, so `--nocapture`
is not what decides whether it shows.

**A green retry is a hidden flake.** cargo-nextest retries mark a test `FLAKY` and still exit 0.
Pass `--flaky-result fail` in CI (nextest 0.9.131+), or fix the flake.

**`compile_fail` doctests check less than they say.** On stable, a ```` ```compile_fail,E0308 ````
block passes when the code fails with any error — it passed with E0499. Only nightly checks the
code. To test that misuse fails to compile for the right reason, use `trybuild`, which compares
the compiler's message.

**`cargo check` is not `cargo build`.** Errors raised during monomorphization, such as a
const-generic `assert!` on `N`, pass `cargo check` and fail `cargo build` with E0080. Before
reporting that generic or const code compiles, build or test it.

**Two runs of `#[sqlx::test]` against one Postgres server destroy each other.** Each test's
database is named from a hash of the test's path, and an existing one of that name is dropped
first, so the owner's run and an agent's (or two agents') delete each other's databases mid-test and
fail with 23505 on `pg_database_datname_index`. Every run that reaches the database takes one
machine-wide lock first, the baseline and a single filtered test included: through the project's
test script when it has one, otherwise with this command, the same lock file for everyone on the
machine:

```sh
# Linux
flock /tmp/<project>-db-tests.lock cargo nextest run -p <crate>
# macOS has no flock(1); this holds the lock until cargo exits and returns cargo's exit code
perl -MFcntl=:flock -e '$^F = 99; open my $f, ">", shift or die; flock $f, LOCK_EX or die;
  exec @ARGV or die' /tmp/<project>-db-tests.lock cargo nextest run -p <crate>
```

Write the command out each time; a command kept in a shell variable splits on its quotes and does
not run. Without `$^F = 99`, perl closes the lock file when `exec` starts cargo, so the lock is
released before the tests run and protects nothing.

**cargo-llvm-cov's per-file summary can report a covered line as missed.** Each test binary and
each generic instantiation is a separate copy of a function, and the summary counts, per function,
the best-covered copy, so a line run only in another copy shows as missed while the lcov output and
`--show-missing-lines` list nothing. Cover the line within one binary, ideally with a unit test in
the same module. `llvm-cov report --show-functions` lists each instantiation and finds the copy
that missed it.

Async tests: see `#[tokio::test]` in [async and concurrency](async-and-concurrency.md).
