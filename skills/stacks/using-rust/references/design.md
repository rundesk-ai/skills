# Design

Read this when shaping a feature into modules, types and functions, when a value has states or
rules a type could enforce, when separating I/O, time or randomness from the rule that uses them,
or when adding a trait for testing. The project's own layout comes first; these are the defaults
where it has none. Snippets elide bodies with `/* ... */`; the complete ones compile on stable Rust.

## Keep together what changes together

A module owns one responsibility: a type, the rules that keep it valid, the functions that act on
it, and their tests. A change to that responsibility touches one module. A module named for a kind
of item owns nothing, so every change touches all of them and no file holds the rule.

```text
// Good: each module is one responsibility, with its types, rules and tests.
src/
├── main.rs       reads args and config, wires the parts, prints
├── error.rs      the crate's error type, shared by every module
├── session.rs    Session, its expiry rule, its tests
├── store.rs      where sessions are kept
└── http.rs       turns requests into calls on session and store

// Bad: grouped by kind. Adding expiry edits four files, and none of them owns it.
src/
├── models.rs  types.rs  traits.rs  utils.rs  helpers.rs  constants.rs
```

A crate-level `error.rs` is the accepted exception: the error type is one responsibility that every
module shares.

Rust adds a reason beyond tidiness. Privacy is per module: a struct's private fields are visible to
its module and that module's children (which is how `mod tests` reaches them), and to nothing else.
Keep the type and every function that may break its invariants in one module, and the compiler
stops the rest of the crate from building an invalid value.

## Keep apart what changes for different reasons

Parsing input, deciding what to do, storing state and presenting output change for different
reasons: a new file format, a new business rule, a new database, a new screen. Code that mixes them
changes for all four, and a test of the rule needs all four set up.

```rust
// Good: parse, decide and present are separate functions; each is tested alone.
pub struct Reading { pub sensor: String, pub celsius: f64 }

pub fn parse_reading(line: &str) -> Option<Reading> {
    let (sensor, value) = line.split_once(',')?;
    Some(Reading { sensor: sensor.to_owned(), celsius: value.trim().parse().ok()? })
}

pub fn readings_over(readings: &[Reading], limit: f64) -> Vec<&Reading> {
    readings.iter().filter(|reading| reading.celsius > limit).collect()
}

pub fn write_readings(readings: &[&Reading], out: &mut impl std::io::Write) -> std::io::Result<()> {
    for reading in readings {
        writeln!(out, "{} {:.1}", reading.sensor, reading.celsius)?;
    }
    Ok(())
}

// Bad: reading the file, the threshold rule and printing in one function. Testing the rule
// needs a file on disk and captured stdout, and a new output format edits the rule's code.
pub fn check(path: &str) {
    for line in std::fs::read_to_string(path).unwrap().lines() {
        let parts: Vec<&str> = line.split(',').collect();
        let t: f64 = parts[1].trim().parse().unwrap();
        if t > 85.0 { println!("{} {:.1}", parts[0], t); }
    }
}
```

The same split holds across crates: a library crate holds the rules, and the binary owns
arguments, the environment, logging setup and the exit code.

## Make invalid states impossible to build

A rule the type system enforces cannot be forgotten by a caller or the next edit, and it
is checked once at compile time instead of on every call. Before adding a flag, an `Option` field
or a runtime check, ask whether a type can make the wrong value impossible to build.

**One enum, not flags and optional fields.** When some fields are valid only in some states, the
struct allows every mix, and every reader must check which mix it holds.

```rust
// Good: each state carries only its own data; `plan` exists only while active.
pub enum Subscription {
    Trial { ends_at: SystemTime },
    Active { started_at: SystemTime, plan: Plan },
    Canceled { canceled_at: SystemTime, reason: CancelReason },
}

// Bad: a canceled subscription with a plan and no reason compiles, and so does every other mix.
pub struct Subscription {
    pub is_trial: bool,
    pub is_canceled: bool,
    pub plan: Option<Plan>,
    pub cancel_reason: Option<CancelReason>,
}
```

Each `match` on the enum is exhaustive, so a new state fails to compile wherever it is not yet
handled.

A `bool` field is right for one independent yes or no that every combination allows: `is_verified`,
`is_archived`, `has_avatar`. When the fact needs its when or why kept, as consent or a deletion
does, store that instead: `email_consent: Option<Consent>` with the time and source, not
`has_email_consent: bool`. Reach for an enum only when flags exclude each other (`is_trial` and
`is_canceled` both true is meaningless), when a flag decides which other fields are valid, or when a
third value is likely ("paused"). Several independent switches stored or sent together, such as
permissions, are a set: the `bitflags` crate, or a small struct of `bool` fields. A `bool`
*parameter* is a different problem, because `true` at the call site does not show what it sets: see
the signatures pair in [idioms](idioms.md).

**Parse at the edge, then pass the parsed type.** Check outside data once, where it enters, into a
type whose constructor is the only way in (`Email::parse`, `NonEmpty::from_vec`). Functions inside
take that type, so they cannot receive an unchecked value and never check again.

```rust
// Good: only `Email::parse` builds an `Email`, so `send_welcome` cannot get a bad address.
pub fn send_welcome(to: &Email) -> Result<(), MailError> { /* ... */ }

// Bad: every function re-validates, or trusts that a caller did.
pub fn send_welcome(to: &str) -> Result<(), MailError> {
    if !to.contains('@') { return Err(MailError::BadAddress); }
    /* ... */
}
```

The same holds for numbers with a range or a unit: `Percent` (0 to 100), `Port`, `Cents`,
`AccountId`. A newtype costs nothing at runtime. A collection that must not be empty can be a
`NonEmpty<T>` holding a `head: T` and a `tail: Vec<T>`, so its `first()` returns `&T`, not
`Option<&T>`. The newtype and its constructor are in [idioms](idioms.md).

**Typestate, when steps must happen in order.** A marker type parameter records the step, and each
method exists only on the steps where it is valid. Calling it too early is a compile error (E0599),
not a runtime check.

```rust
use std::marker::PhantomData;

pub struct Draft;
pub struct Sent;
pub struct Letter<State> { body: String, state: PhantomData<State> }

impl Default for Letter<Draft> {
    fn default() -> Self { Letter { body: String::new(), state: PhantomData } }
}

impl Letter<Draft> {
    pub fn write(mut self, text: &str) -> Self { self.body.push_str(text); self }
    // Consumes the draft: the draft cannot be sent twice or edited after sending.
    pub fn send(self) -> Letter<Sent> { Letter { body: self.body, state: PhantomData } }
}

impl Letter<Sent> {
    pub fn body(&self) -> &str { &self.body }
}
```

Use typestate for a protocol or a lifecycle with a few fixed steps (connect, authenticate, use). It
adds a type per state, so a state that changes at runtime from data, such as an order loaded from
a database, is an enum instead.

**A builder for many optional settings.** A constructor with more than three or four parameters,
several of them optional, is unreadable at the call site and grows a new argument every release.

```rust
// Good: required values in `builder`, the rest named, defaults in one place.
let client = Client::builder("https://api.example.com")
    .timeout(Duration::from_secs(5))
    .retries(2)
    .build();

// Bad: which number is which, and what do `None` and `true` mean?
let client = Client::new("https://api.example.com", Some(5), None, 2, true);
```

`build` returns `Result` when settings can conflict; a setting that is required goes into
`builder(..)`, never into a check inside `build` that fails at runtime.

## Decide in pure functions; do I/O at the edges

When a rule needs data from storage or the network, load it first, decide in a function that takes
values, then carry out what it returned. Return an enum of actions when the decision has several
outcomes, so the caller's `match` is the only place effects happen.

```rust
use std::time::{Duration, Instant};

#[derive(Clone)]
pub struct Session { pub last_used: Instant }

#[derive(Debug, PartialEq)]
pub enum Verdict { Valid, Expired }

// Good: a plain function of its inputs; the caller loads the session and acts on the verdict.
pub fn check_idle(session: &Session, now: Instant, idle_limit: Duration) -> Verdict {
    if now.saturating_duration_since(session.last_used) >= idle_limit {
        Verdict::Expired
    } else {
        Verdict::Valid
    }
}
```

```rust
// Bad: the rule reads the clock and deletes from storage itself. Its only possible test
// sleeps for thirty minutes or never checks the boundary.
pub fn validate(store: &mut HashMap<String, Session>, token: &str) -> bool {
    match store.get(token) {
        Some(s) if s.last_used.elapsed() < Duration::from_secs(1800) => true,
        _ => { store.remove(token); false }
    }
}
```

## Pass in time, randomness and configuration

A function that reads `SystemTime::now()`, `Instant::now()`, `rand::rng()` (`thread_rng()` before
rand 0.9) or `env::var` gives a different answer each run, so its tests sleep, retry or depend on
the order they run in. Take the value as an argument and the function is deterministic: the same
inputs give the same output.

```rust
// Good: the test states the exact boundary and runs in microseconds.
#[test]
fn expires_exactly_at_the_idle_limit() {
    let start = Instant::now();
    let limit = Duration::from_secs(30 * 60);
    let session = Session { last_used: start };
    assert_eq!(check_idle(&session, start + limit - Duration::from_secs(1), limit), Verdict::Valid);
    assert_eq!(check_idle(&session, start + limit, limit), Verdict::Expired);
}

// Bad: slow, flaky under load, and it cannot reach the thirty-minute boundary at all.
#[test]
fn expires() {
    let session = Session { last_used: Instant::now() };
    std::thread::sleep(Duration::from_millis(50));
    assert!(session.last_used.elapsed() > Duration::ZERO);
}
```

- **Time.** Read the clock once at the edge (the request handler, the loop's top) and pass `now`
  down. A long-lived struct that needs the clock in many places takes a clock field, `fn() ->
  Instant` or a small trait, set to a fixed or stepped clock in tests. Under Tokio,
  `#[tokio::test(start_paused = true)]` (the `test-util` feature) advances timers without waiting;
  it runs only on the current-thread runtime, so keep timing tests apart from the multi-thread
  tests that look for races.
- **Randomness.** Take `&mut impl rand::Rng`; tests pass a seeded generator. `StdRng`'s sequence may
  change between rand releases, so a test that records generated values seeds one whose output is
  stable, such as `ChaCha8Rng::seed_from_u64(7)` from `rand_chacha`.
- **Configuration.** Read the environment and files once, in `main`, into a typed `Config`; pass
  the fields a function needs. `std::env::set_var` is `unsafe` in edition 2024, so a test that
  sets variables to steer the code is a design smell as well as a race.
- **Order.** Output, hashes and snapshots built from a `HashMap` change between runs. Collect into
  a `BTreeMap`, or sort, wherever the order is visible.

A project that wants the seam enforced lists the calls in `clippy.toml`, each with the replacement:

```toml
disallowed-methods = [
    { path = "std::time::SystemTime::now", reason = "take `now` as an argument; only main reads the clock" },
    { path = "std::env::var", reason = "read configuration once into Config in main" },
]
```

`main.rs` and the clock's one home then carry `#[expect(clippy::disallowed_methods, reason = "...")]`.

## Take the narrowest input

A function takes what it reads. `&mut App` hands it every field, couples it to the whole program,
and borrows all of `App` for the call, which fails with E0502 when the caller is iterating another
field.

```rust
// Good: callers and tests pass plain values; the output goes wherever the caller chooses.
pub fn write_totals(orders: &[Order], out: &mut impl Write) -> io::Result<()> { /* ... */ }

// Bad: needs a whole App to test, prints where nobody can capture it, borrows everything.
pub fn print_totals(app: &mut App) { /* reads app.orders, println! */ }
```

- Borrow (`&str`, `&[T]`, `&Path`) rather than own, unless the function stores the value.
- Accept `impl Iterator<Item = T>` or `impl IntoIterator` when the function only walks the items.
- Write to `impl Write`. A test passes a `Vec<u8>` and reads the bytes back; `main` passes a locked,
  buffered stdout.
- Return data rather than mutating a parameter, unless the mutation is the point (`fn push`).

## Add a trait only at a real boundary

A trait earns its place where the program crosses into something it does not own: storage, the
network, the clock, another process. Define it in the code that uses it, with only the methods that
code calls, and test with an in-memory fake that behaves like the real thing.

```rust
// Good: a small trait the consumer owns, and a fake that stores real data.
pub trait SessionStore {
    fn fetch(&self, token: &str) -> Option<Session>;
    fn insert(&mut self, token: String, session: Session);
    fn remove(&mut self, token: &str);
}

#[derive(Default)]
pub struct MemoryStore(HashMap<String, Session>);

impl SessionStore for MemoryStore {
    fn fetch(&self, token: &str) -> Option<Session> { self.0.get(token).cloned() }
    fn insert(&mut self, token: String, session: Session) { self.0.insert(token, session); }
    fn remove(&mut self, token: &str) { self.0.remove(token); }
}
```

- Take the trait as a generic (`fn touch<S: SessionStore>(store: &mut S, ..)`); use `dyn` only to
  pick the implementation at runtime.
- **Never add a trait per struct** (`UserServiceTrait` beside `UserService`) only so a mocking crate
  can stub it. A mock that asserts which methods were called breaks on every refactor and proves
  nothing about behavior. Pure logic needs no seam at all; test it with values.

A database query is storage like the map above. An `async fn` that selects rows, decides inline
and updates can be tested only against a database, one setup per edge. Select, pass the rows to a
plain `fn` that returns the decision, then write what it returned: the `fn` gets a unit test per
edge, and one database test per route or command proves the queries and the wiring.

## One job per function, tested where it lives

- A function does one thing its name says. A name that needs "and" (`load_and_validate`) is two
  functions; a body split into commented sections is one function per section.
- Do not extract a three-line function with one caller only to shorten another. Extract when it has
  a name worth reading, a second caller, or a behavior worth its own test.
- Unit tests live beside the code in `#[cfg(test)] mod tests`, so they can reach private functions
  and move with the module. `tests/` holds tests through the public API only. One behavior per
  test, so a failure names what broke; how to name it is in [naming](naming.md).
