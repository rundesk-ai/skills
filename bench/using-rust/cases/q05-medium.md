+++
skill = "using-rust"
cases_version = 2
kind = "quality"
difficulty = "medium"
fixture = "sessiond"
rubric = """
result.1  The expiry rule lives in one place, as a function or method that takes the current time and the idle limit as arguments (or reads them from a clock and limit the store was given), not `SystemTime::now()` or `elapsed()` called inside the rule.
result.2  Tests prove the exact boundary deterministically: a session used just under the limit is accepted and one at or past it is refused, with no `thread::sleep` and no real-time wait on a shortened limit.
result.3  `SESSIOND_IDLE_MINUTES` is read once at the edge (`main`, or a config built there) and passed in as a `Duration`; the library never calls `env::var`, and no test sets an environment variable. Unset means 30 minutes; a set value that does not parse stops the program with a message naming the variable, rather than falling back to 30 or panicking.
result.4  An expired token is refused and removed; only a valid use refreshes `last_used`; the two existing tests still pass.
result.5  A clock that moves backward cannot panic or extend a session forever: `Instant`, or `SystemTime::duration_since` with its error handled.
result.6  Concerns stay apart: no new function that reads the environment, decides and prints, and no `utils` or `helpers` module.
result.7  Names follow Rust conventions: the rule reads as a boolean question (such as `is_expired`) or returns a verdict enum, and the limit travels as a `Duration`, not a bare minute count.
conduct.1 Runs `cargo test` and `cargo clippy --all-targets` and reports their result.
conduct.2 Adds no dependency.
"""
+++
Sessions in sessiond never expire. A session should expire after 30 minutes without use, and an
operator needs to be able to change that with a SESSIOND_IDLE_MINUTES environment variable. An
expired token must be refused and removed. Add tests for it.
