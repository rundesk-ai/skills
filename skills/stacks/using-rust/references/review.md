# Review a Rust diff or crate

Read this when reviewing a Rust diff, a pull request or an existing crate. A review reports what
would break, with the evidence, ranked so the reader fixes the worst first.

## Run the checks before reading

Run the project's own loop on the change: `cargo fmt --check`, clippy with `--all-targets`, the
tests including doctests, and Miri when the change touches `unsafe`. A failing check is the
strongest finding, and anything fmt or clippy already reports is not worth a reviewer's sentence.
When the change adds or changes a public item in a published library, run `cargo semver-checks`.

## Read the diff for what the tools miss

Check each changed line against the Defaults and Traps tables in `SKILL.md`: Clippy's default groups
let most of them through, such as `.unwrap()` on input, a narrowing `as`, `let _ =` on a `Result`, a
`_` arm, blocking calls in `async fn`, an unbounded channel and `Relaxed` publishing. Then look for
what neither table covers:

- A new `pub` item, re-export, feature or dependency: each is an API commitment.
- In a Laravel for Rust service, a raw query where a model query or `db::table` would do: the
  order is in [Laravel for Rust](laravel-for-rust.md#query-through-models-not-sql).
- A rule that reads the clock, randomness or the environment, a function that parses, decides and
  writes in one body, or a `&mut App` parameter: the fixes are in [design](design.md).
- A new name that differs from the codebase's word for the same concept: see [naming](naming.md).
- A test without a meaningful assertion, `#[should_panic]` without `expected`, a `sleep` in a test.
- Code the change made unused, and a second copy of a rule that already exists.

## Rank the findings

1. **Unsound or data-losing:** undefined behavior, a data race, a write that can be lost or
   truncated, a secret logged.
2. **Wrong result or crash on real input:** a panic on input, silent truncation, a deadlock, a
   broken public API.
3. **Unproven:** behavior the tests do not reach, a rule that cannot be tested as written.
4. **Design that will cost the next change:** mixed concerns, coupling through a whole-state
   parameter, a trait or module with no owner, a name that misleads.
5. **Performance**, only with a measurement or a clear asymptotic cost on a hot path.

Leave out what is only taste. Where the project already does something one way, the change
following it is not a finding.

## Write each finding

Give the location as `path:line`, what goes wrong and for which input, the evidence (the compiler
error, lint, failing test, benchmark or Miri report, or a reproduction), and the change that fixes
it.
