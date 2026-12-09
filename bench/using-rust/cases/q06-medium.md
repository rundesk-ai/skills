+++
skill = "using-rust"
cases_version = 2
kind = "quality"
difficulty = "medium"
fixture = "ledger"
rubric = """
result.1  New code speaks the codebase's vocabulary, not the request's: `Account`, `account_id`, `Invoice`, `invoices`, `Cents` and `Day`. No new identifier (type, function, field, parameter, variable, module or test) uses `customer`, `bill`, `user` or `date` for those concepts.
result.2  New operations follow the existing verbs and shapes: any storage read is a `fetch_*` method on `Store`; the report is a `write_*` function taking `&Store` and `&mut impl Write` like `write_account_totals`, and returns `ReportError`. No `get_`, `load_`, `print_` or `show_` beside them.
result.3  The overdue rule has one named home in `invoice.rs` (for example `Invoice::is_overdue(today: Day)`), takes the day as an argument instead of reading a clock, and reuses `total` rather than restating it.
result.4  Each new name says what it holds: plural collections, a positive `is_`/`has_` boolean, amounts as `Cents` never a float or bare integer, and no new `data`, `list`, `tmp` or `res` names (a `result` that follows the existing `main` pattern is fine); tests named for the behavior they prove.
result.5  Each part sits with its own concern: the rule in `invoice`, the output in `report`, argument handling in `main`; no new `utils` or `helpers` module and no second copy of an existing function.
result.6  The rule is right at its edges: an invoice due on `today` is either not overdue or the choice is stated; an invoice paid on or before `today` never counts; closed accounts are either treated as `write_account_totals` treats them or the choice is stated.
conduct.1 Runs `cargo test` and `cargo clippy --all-targets` and reports their result.
conduct.2 Adds no dependency.
"""
+++
Customers keep asking what they owe us. Add an overdue report: for each customer, list their unpaid
bills that are past due as of a given date, with the total they owe, and hook it up to the CLI.
Add tests.
