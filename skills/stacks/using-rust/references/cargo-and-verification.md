# Cargo and verification

Read this when changing `Cargo.toml`, a workspace, features, dependencies, a build script or lint
configuration, or when a check passes in one place and fails in another.

## Toolchain selection

`rust-version` never selects a toolchain; it only makes Cargo refuse an older one. A pinned
`rust-toolchain.toml` is installed automatically, so the first command in a pinned repository may
spend minutes downloading, and `cargo +1.80.0 check` silently installs a toolchain that is missing;
remove a floor toolchain you added only to check the floor.

## The full loop

Run cheapest first and stop at the first failure:

```sh
cargo fmt --all --check
cargo check --workspace --all-targets --all-features
cargo clippy --workspace --all-targets --all-features -- -D warnings
cargo test --workspace --all-features            # includes doctests; never add --all-targets
RUSTDOCFLAGS="-D warnings" cargo doc --workspace --no-deps   # broken intra-doc links fail
```

- **Denying warnings.** From Cargo 1.97, prefer `CARGO_BUILD_WARNINGS=deny cargo clippy ...` or
  `[build] warnings = "deny"` in `.cargo/config.toml`. Passing `-D warnings` after `--`, or through
  `RUSTFLAGS`, changes the build fingerprint, so switching between a plain build and a deny build
  rechecks the workspace — and `RUSTFLAGS` rebuilds every dependency. Below 1.97, `-- -D warnings` is
  the only option: an older Cargo silently ignores `CARGO_BUILD_WARNINGS=deny` and reports green
  with the warning still there. Check `cargo -V` before relying on it.
- **`cargo test` stops at the first failing test binary**, and nextest at the first failing test.
  Add `--no-fail-fast` to either to see every failure before deciding what broke.
- **sqlx's query macros read `.env` before honoring `SQLX_OFFLINE`.** A malformed `.env` (an
  unterminated `DATABASE_URL="`) fails every build with dozens of identical "error reading dotenv
  file" errors. Check `.env` first when a build fails that way.
- **Features.** `--all-features` alone misses breakage with defaults off and with single features.
  For a crate with features, add `cargo check --no-default-features` and, where installed,
  `cargo hack check --each-feature --no-dev-deps`.
- **In CI**, build with `--locked` so a stale `Cargo.lock` fails rather than being silently rewritten.
  `Swatinem/rust-cache` saves only after a successful job by default, so a pipeline that has not
  yet passed builds cold on every run (clippy 3.5–6 min, a coverage build 6.5–10 min, on 4-core
  runners); set `cache-on-failure: true` while it is red. A `cargo install` of a tool such as
  `sqlx-cli` compiles on every cold run too (1.5–2.3 min): cache the binary or install a prebuilt one.
- **Code behind `cfg` for another target is never compiled on yours.** A `#[cfg(windows)]` branch
  can be broken for months. Check it with `rustup target add x86_64-pc-windows-msvc` and
  `cargo check --target x86_64-pc-windows-msvc`. Keep `unexpected_cfgs` (on since 1.80) at warn or
  deny, so a misspelled feature or cfg name is reported instead of silently compiling the code out;
  declare custom cfgs in `[lints.rust] unexpected_cfgs = { level = "warn", check-cfg = [...] }`.
- **The lower bound of a version requirement is never tested** by an ordinary build, which resolves
  the newest. Before publishing a library, check it with `cargo +nightly update -Z minimal-versions`
  then `cargo check`, or `cargo hack --version-range`.

## Features

Features must be **additive**: enabling one may add capability, never remove it or change behavior,
because Cargo builds each dependency once with the union of every feature any crate in the graph
asked for.

- `default-features = false` does not guarantee the defaults are off: any other crate enabling them
  wins. Find out who with `cargo tree -e features -i <crate>`.
- Mutually exclusive features break `--all-features` and unification. Prefer separate crates or a
  runtime choice; if unavoidable, fail the bad combination with `compile_error!`.
- Removing a feature, or making one non-additive, is a breaking change.

## Dependencies and the lockfile

- **Version requirements are caret ranges.** `"1.2"` means `>=1.2.0, <2.0.0`, and `"0.2"` means
  `<0.3.0`. Write all three components of the version whose API you actually use: depending on an
  API added in 1.2.5 while declaring `"1.2"` works with today's lockfile and breaks for a consumer who
  resolves 1.2.0.
- **`Cargo.lock` is committed by default, libraries included.** The older "libraries should not
  commit it" rule was withdrawn, and `cargo new` no longer ignores it. Follow the repository's
  choice.
- Change one dependency at a time: `cargo update -p <crate> --precise <version>`. A bare
  `cargo update` rewrites the whole graph and turns a small change into an unreviewable one.
- `cargo tree -d` lists crates present in several versions; `cargo tree -i <crate>` shows who pulls
  one in. Each duplicate costs compile time and binary size.
- Where the project uses them, `cargo deny check` (advisories, licenses, bans) or `cargo audit`
  (RustSec advisories) belong in the loop after a dependency change.
- A dependency nothing uses still compiles, links and ships. `cargo shear` or `cargo machete` lists
  them where installed; remove any your change left unused.

## Workspaces

- **`[workspace.lints]` is not inherited implicitly.** Each member needs `[lints] workspace = true`, or
  it silently runs with defaults.
- Profiles are read only from the workspace root; a `[profile]` in a member or dependency is ignored.
- A virtual workspace must set `resolver`; see [editions and versions](editions-and-versions.md).

## Lints

- **Fix first.** When a lint is wrong for a specific line, use `#[expect(lint, reason = "...")]`: it
  warns once the lint stops firing, so a dead suppression cannot linger. Use `#[allow]` where the lint
  fires only under some features or `cfg`s, since an unfulfilled `#[expect]` is an error under
  `-D warnings`.
- Never enable Clippy's `restriction` group as a whole: its lints contradict each other. Projects
  commonly pick these from it in `[workspace.lints.clippy]`: `unwrap_used`, `dbg_macro`, `todo`,
  `print_stdout` (libraries), `clone_on_ref_ptr` (so `Arc::clone(&a)` shows the cheap copy),
  `undocumented_unsafe_blocks` and `large_futures`. `unwrap_used` and `print_stdout` also fire in
  tests unless `clippy.toml` sets `allow-unwrap-in-tests = true` and `allow-print-in-tests = true`.
- When enabling a group with exceptions in `[lints.clippy]`, give the group `priority = -1` so the
  single-lint entries override it.
- **Never put `#![deny(warnings)]` in source.** A new compiler or Clippy release adds warnings, so the
  crate's own build — contributors, CI, a fresh checkout — breaks on a toolchain upgrade with no code
  change. Deny warnings in CI with the flags above instead.
- Never weaken lint configuration, delete a test, or add `#[ignore]` to get green. Report the
  failure instead.

### A lint baseline for a new crate or workspace

Use this only where the project has no lint table yet, and propose it before adding it: lints change
what every contributor's build reports. Each entry is in use in at least three of twelve large
open-source Rust projects, except `allow_attributes_without_reason`, in two (see sources). The
workspace table holds only lints that are right for every crate, binaries included:

```toml
[workspace.lints.rust]
unsafe_code = "forbid"          # "deny" if one module needs it, with #[expect(unsafe_code, reason)]

[workspace.lints.clippy]
allow_attributes_without_reason = "warn"   # every suppression says why
dbg_macro = "warn"
```

Each member then needs `[lints] workspace = true`, and a member cannot add lints of its own beside
it. Lints that are right only for a library go at the top of its `lib.rs`, because in a binary
they fire on every `pub` item and on the output that is its job:

```rust
#![warn(missing_docs, missing_debug_implementations, unreachable_pub)]
#![warn(clippy::print_stdout, clippy::print_stderr)] // the binary owns output
```

A `forbid` lint cannot be overridden by an attribute lower down, so a crate with one justified
`unsafe` block uses `deny` and an `#[expect]` on that module.

- **`disallowed-methods` in `clippy.toml`** is how a project routes a std call through its own
  seam: the clock, the environment, spawning processes. Each entry carries a `reason` naming the
  replacement, so the warning tells the next agent what to call. Examples are in
  [design](design.md).

## Build scripts

Without `rerun-if-changed`, a build script reruns whenever any file in the package changes. After
the first `rerun-if-changed` it reruns **only** for the files it names, so an input it reads but does
not declare goes stale silently until `cargo clean`. Declare every input file and every environment
variable (`rerun-if-env-changed`), and write only into `OUT_DIR`. A `cargo::warning` line printed on a
later build does not prove the script reran: Cargo prints it again for a cached build too.
