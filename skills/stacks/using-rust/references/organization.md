# Organization

Read this when adding a module, crate, binary, feature or workspace member, when moving code
between them, or when a build is slow because of how the crates are arranged. Each rule here has a
consequence beyond style: a compile error, a broken release, or a slower build.

## Modules

- **Follow the file layout the crate already uses.** For a new crate, use `src/net.rs` beside a
  `src/net/` directory rather than `src/net/mod.rs`, so the editor does not fill with tabs named
  `mod.rs`. Never create both: `E0761 file for module 'net' found at both "src/net.rs" and
  "src/net/mod.rs"`. It happens when you add `net/` next to an existing `net.rs`.
  `clippy::mod_module_files` enforces the choice.
- **Name imports; do not glob them.** `use crate::a::*; use crate::b::*;` compiles until `b` gains an
  item with a name `a` already has. Then it fails with `E0659 ... is ambiguous`. Cargo's SemVer rules
  let a dependency add an item in a minor release, so a glob import of another crate breaks on a
  `cargo update` you did not review. `use super::*` inside `mod tests` is the accepted exception.
- **`pub(crate)` for anything outside the public API.** A `pub fn` in a `pub mod` of a library never
  gets a dead-code warning, because the compiler assumes an outside caller exists. The same function
  as `pub(crate)` reports `function 'x' is never used`, so dead code becomes visible again.
- **One path per item.** Re-export deliberately (`pub use`) to build the public facade, and do not
  leave a second path to the same item behind after a move.
- **A module owns everything about its concern:** its settings type and the function that reads
  them, its error type, its CLI subcommands and its test fake live in `queue/`, not in shared
  `config`, `errors` or `console` modules. A shared module that collects each subsystem's piece
  splits every change in two, and an edit to `queue/` misses the other half. Only what
  belongs to the whole binary, such as `main` and the command list, sits at the top. A web service
  is the exception: it keeps Laravel's top-level folders by kind (`http/handlers`, `models`,
  `services`, `jobs`, `console`, `config`), grouped by domain inside each, as
  [Laravel for Rust](laravel-for-rust.md) lays out.
- **Order within a file:** the type first, its `impl` blocks after it, public items before
  private ones, and `mod tests` last.

## Crates and workspaces

- **A crate is the unit of parallel and incremental compilation.** A chain of crates, each depending
  on the one before, builds one at a time. A wide graph builds in parallel: one small base crate of
  shared types, independent crates on top of it, and one leaf binary that ties them together.
  Confirm the shape with `cargo build --timings` before splitting crates for speed; the costs of
  generics and proc macros across crates are in [performance](performance.md).
- **Large workspaces: a virtual root manifest and a flat `crates/` directory**, each folder named
  exactly like its crate. A nested tree drifts out of shape as the code grows. Put shared metadata
  in `[workspace.package]` and `[workspace.dependencies]`, and have each member inherit it
  (`version.workspace = true`, `dep = { workspace = true }`, `[lints] workspace = true`).
- **New project automation is a Rust crate (`xtask`)** when the repository has none; keep the
  Makefile or scripts a project already uses. An xtask is portable to Windows, needs no extra
  tools, and the compiler checks it. Add
  `[alias] xtask = "run --quiet --package xtask --"` to `.cargo/config.toml`, and from inside it run
  Cargo as `Command::new(env!("CARGO"))`.

## Split crates by deployment and concern

**Make a separate crate only for a boundary the compiler should enforce.** A crate costs a manifest,
its `pub` items lose dead-code warnings, and a change across crates touches several `Cargo.toml`
files. Split when one of these holds, and use a module otherwise:

- a second deployment needs the code;
- a concern must never import a given dependency, such as billing rules that never import the
  HTTP framework;
- a heavy dependency, such as a cloud SDK or a PDF renderer, belongs to only some deployments, and
  the others should neither compile nor link it;
- a measured build gain, as in the bullet on build shape above.

Size alone, tidiness and one crate per module are not reasons. In a monorepo with several
deployments, lay the crates out by what they are:

```text
crates/
  api/              deployment: the HTTP server
  worker/           deployment: the queue worker
  billing/          concern: its types, rules, errors and storage
  accounts/         concern
  ids/              shared: the identifier types every concern uses
  telemetry/        shared: tracing and metrics setup
```

- **One crate per deployment, named for what ships:** `api`, `worker`. Its `main` reads the
  configuration, builds the state, wires routes or jobs and starts; the dependencies only that
  deployment uses, such as the HTTP framework or the queue client, go in its manifest. A change to
  a deployment's own code then rebuilds and redeploys only it, and `cargo build -p api` builds only
  what `api` needs. Put wiring that tests reach in a `lib.rs` beside `main.rs`: a binary-only crate
  cannot be a dependency, and Cargo skips one with only a warning ("ignoring invalid dependency
  ... which is missing a lib target").
- **One library crate per concern that two deployments share or that must stay isolated:** its
  types, rules, errors and storage functions. A concern one deployment uses stays a module inside
  that deployment until a second one needs it.
- **Dependencies point one way:** a deployment depends on concerns, a concern on shared crates and
  on other concerns, and nothing depends on a deployment. Cargo refuses a cycle ("cyclic package
  dependency"): when two concerns need each other, move the type they share down into a shared
  crate, or let only one depend on the other.
- **Start each library crate's docs with what it may import,** `//! Billing: invoices, their rules
  and storage. Never imports the HTTP framework or the queue client.`, and check it with
  `cargo tree -p billing -e normal --depth 1`, which lists the direct dependencies. Before changing
  a shared crate, list every crate it affects with `cargo tree -i ids -e normal --workspace`, and
  test those crates too.
- **A shared crate holds one kind of thing and is named for it:** `ids`, `money`, `telemetry`,
  never `common`, `utils` or `shared`. Every crate depends on a catch-all, so unrelated code
  collects in it and each edit rebuilds the whole workspace. A shared crate takes its settings as
  arguments and holds no environment reads, no global state and no deployment's HTTP or queue
  types, because every deployment compiles and links it.
- **Reference internal crates by path in `[workspace.dependencies]`,**
  `billing = { path = "crates/billing" }`, and set `version = "0.0.0"` and `publish = false` once in
  `[workspace.package]`, inherited as the bullet above describes.
- **Keep a concern's test fakes in the concern,** behind its `test-util` feature under Features
  below. A fixtures crate that depends on the concern cannot serve the concern's own tests: its
  values are a second copy of the concern's types, and the tests fail with `E0308`. A fixtures
  crate that combines several concerns serves only the deployments' tests.

## Public dependencies

**A dependency's type in your public API ties every caller to that dependency's major version.**
When `geo` takes `units::Meters` from units 1.x and the application uses units 2.x, the build fails
with `E0308 ... two different versions of crate 'units' are being used`. Wrap the type in a
newtype you own, or re-export the crate (`pub use units;`) so callers name the same version. A
semver-major bump of a public dependency is a semver-major change for you.

## Features

- **An optional dependency creates a public feature with its name.** `serde = { optional = true }`
  makes a feature `serde` that callers can enable. Removing or renaming it later is a breaking
  change. Name the feature yourself and refer to the crate as `dep:serde` inside it.
- **Name features for what they add:** `std`, never `use-std` or `with-std`. Never write a negative
  feature (`no-std`), because unification can only ever turn features on.
- **Test helpers other crates' tests need** are not visible under `#[cfg(test)]`, which applies only
  to this crate's own unit tests. `tests/` fails with `E0425`. Gate the helpers with
  `#[cfg(any(test, feature = "test-util"))]`, and enable that feature from
  `[dev-dependencies]` (`mycrate = { path = ".", features = ["test-util"] }`). The helpers then stay
  out of normal builds.

## Names that change what Cargo or the compiler does

- A `-sys` crate only declares the C items and links the library. Cargo allows one package per
  `links` value in a graph, so two crates linking the same C library conflict. Depend on the
  existing `foo-sys` rather than writing a second one.
- A crate-level `Result` alias keeps the error parameter open: `pub type Result<T, E = Error> =
  std::result::Result<T, E>;`. Without the default, any `Result<(), String>` in a module that
  imports the alias fails with `E0107`.
