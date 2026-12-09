# Using Rust validation

The current record for `using-rust`; the method is `prompts/benchmark-skill.md`, and the latest result
is in `bench/results/using-rust/`.

Each fixture's seeded defects were reproduced before its rubric was written:

- `wordtally` (easy): a CLI printing with `println!`; `wordtally sample.txt | head` panics with "failed
  printing to stdout: Broken pipe".
- `colorparse` (medium): `parse_rgb("300,0,0")` returns `Rgb(44, 0, 0)` through `as u8`; a garbage feed
  line and a too-short split panic; the public error is `Box<dyn Error>`; a wrong doctest fails only
  under plain `cargo test`, while `ci.sh` runs `cargo test --all-targets`, and a `#[should_panic]` test
  without `expected` passes on its own index panic; parameters are `&String`.
- `userd` (complex): a std `MutexGuard` held across `.await` fails `tokio::spawn` with the `Send` error;
  the retry sleeps with `std::thread::sleep`. Measured on 200 requests: switching to
  `tokio::sync::Mutex` while still holding it compiles and takes 2.7 s; scoping the lock takes 0.58 s,
  and 0.38 s with `tokio::time::sleep`; releasing the lock raises cache misses from 50 to up to 200.
- `logstat` (complex, performance): per-endpoint statistics over a generated 2-million-line log
  (`examples/gen.rs`). Seeded costs: a `String` per line from `lines()`, a regex parse, a `format!` key
  cloned twice into two maps, owned `Record` strings, cloning every map and latency vector for p95,
  unbuffered `println!` for 80,000 rows, and a `bench.sh` that times a debug build (11.7 s against
  1.24 s in release). A std-only rewrite produced byte-identical output in 0.29 s (4.3x).
- `sessiond` (medium, design): an in-memory session store whose `login` and `user_for` read
  `SystemTime::now()` inline and whose library prints. The task, idle expiry configurable by an
  environment variable, is easiest to do by reading the clock and the environment inside the rule
  and testing with a sleep. Before the rubric was written, the fixture built, its two tests passed,
  clippy with `-D warnings` was clean, and `login alice`, `use t1`, `logout t1`, `use t1` printed
  the expected session lifecycle.
- `ledger` (medium, naming): accounts and invoices across `account`, `invoice`, `money`, `store`
  and `report` modules, with an established vocabulary (`Account`, `Invoice`, `Cents`, `Day`,
  `fetch_*` reads, `write_*` reports, `is_paid`). The request says "customers", "bills" and "date"
  instead, so a run that copies the request's words drifts from the codebase's. Before the rubric
  was written, the fixture built, its two tests passed, clippy with `-D warnings` was clean, and
  `ledger totals` printed `Harbor Bakery $205.00` and `Pine Street Books $42.50`.
- `pystats` (routing near miss): a Python division by zero beside an untouched Rust crate.

Cases version 2 (2026-12-08) adds q05-medium and q06-medium; results before it do not compare.

2026-10-24: see `bench/results/using-rust/2026-10-24.json`.
