# Naming

Read this when naming or renaming anything: a type, function, field, variable, module, config key
or test. A reader should know what a thing is, and what it holds, from its name alone. Names that
agree across the codebase let a reader guess a name before searching for it; names that drift make
every search miss.

## Use the codebase's words before inventing one

Before naming anything, search for how the code already names the concept and its operations:
`rg -w 'account|user|customer' src/`, then the verbs beside them (`fetch_`, `load_`, `get_`,
`find_`). Use those names, not the request's words: the request's word is often a synonym, and
every synonym gives the concept a second name that a search for the first misses.

- **One term per concept, everywhere it appears:** the type, its fields, function parameters,
  local variables, module and file names, config keys, CLI flags, log fields, metrics, error
  messages and test names. Once it is an `Account`, it is never a `User`, `Customer` or `Member` in
  new code, and a parameter holding one is `account`, not `acct`, `u` or `data`.
- **One verb per operation.** If the code loads from storage with `fetch_*`, a new function that
  loads from storage is `fetch_*` too, not `get_*`, `load_*` or `retrieve_*`. A new verb tells the
  reader the operation is different; use one only when it is.
- **Keep a pair intact.** `start` goes with `stop`, `open` with `close`, `begin` with `end`,
  `insert` with `remove`, `lock` with `unlock`. Never `start` with `end`, or `create` beside
  `remove` for the same kind of thing.

```rust
// Good: the new code uses the codebase's terms (it already has `Account` and `fetch_*`).
pub fn fetch_account(store: &Store, account_id: AccountId) -> Result<Account, StoreError>;
pub fn fetch_invoices(store: &Store, account_id: AccountId) -> Result<Vec<Invoice>, StoreError>;

// Bad: one concept, three names, and a new verb for the same operation.
pub fn fetch_account(store: &Store, account_id: AccountId) -> Result<Account, StoreError>;
pub fn get_user_bills(db: &Store, uid: u64) -> Result<Vec<Invoice>, StoreError>;
```

## Make the name say what the thing is

- **Functions are verbs or questions; types and values are nouns:** `parse_header`, `is_expired`,
  `Invoice`, `retry_policy`. A function named with a noun (`fn invoice_total_logic`) hides what it
  does. Getters and conversions are the exception: they follow the table below (`fn len`,
  `fn name`, `fn as_str`).
- **A collection is plural; one element is singular:** `invoices` holds `Invoice`s, and the loop
  reads `for invoice in &invoices`. A map says both sides: `invoice_by_id`, `accounts_by_email`.
- **Say what the value means, not its type or how it was made:** `unpaid_invoices`, not
  `invoice_vec`, `filtered` or `result`. `data`, `info`, `item`, `value`, `tmp`, `obj`, `thing` and
  `stuff` say nothing; nor do `new_` and `old_` once the change is merged.
- **Booleans read as true-or-false questions, phrased positively:** `is_paid`, `has_overdue`,
  `can_retry`. Never `is_not_disabled` or a bare `flag`, `status` or `check`.
- **Units and meaning belong in the type,** or in the name when a type is not possible:
  `timeout: Duration`, `price: Cents`, `account_id: AccountId`. A bare `u64` named `timeout` or
  `id` makes the reader guess the unit or which id. A time field names the moment: `created_at`,
  `expires_at`, not `created` or `time`.
- **Spell words out.** `account`, not `acct`; `request`, not `rq`. Keep only abbreviations every
  Rust reader knows (`id`, `url`, `http`, `io`, `ctx` where the project uses it) and the
  codebase's own established ones. A single letter is for a short closure (`|a, b|`), a loop index,
  or a generic type parameter (`T`, `E`).
- **Length grows with scope.** A two-line closure's `x` is fine; a field or public function name
  carries its full meaning, because its reader is in another file.
- **Name for the domain:** `Invoice`, `RetryPolicy`. `Manager`, `Helper`, `Handler`, `Util`,
  `Data`, `Info` and `Processor` say only that something exists, unless the framework gives the
  word a meaning, as axum does for a handler.

## Rust's naming conventions

The compiler warns on wrong casing; the rest are the Rust API Guidelines' conventions, which
callers use to guess a name before they look it up.

| What | Convention | Good | Bad |
|---|---|---|---|
| Type, trait, enum variant | `UpperCamelCase`, acronyms as words | `HttpClient`, `Verdict::Expired` | `HTTPClient`, `VERDICT_EXPIRED` |
| Function, method, module, variable | `snake_case` | `idle_limit`, `fn parse_header` | `idleLimit`, `fn parseHeader` |
| Constant, static | `SCREAMING_SNAKE_CASE` | `MAX_RETRIES` | `maxRetries` |
| Getter | the field name | `fn name(&self)` | `fn get_name(&self)` |
| Constructor | `new`, `with_*`, `try_new` or `from_*` | `Config::with_timeout(d)` | `Config::create_config_obj(d)` |
| Conversion | `as_*` free borrow, `to_*` costly, `into_*` consuming | `as_str`, `to_vec`, `into_inner` | `get_string` |
| Iterator method | `iter`, `iter_mut`, `into_iter` | `fn iter(&self)` | `fn get_all_items(&self)` |
| Error type | what failed, ending in `Error`; variants name the cause | `ParseError::MissingField` | `Errors::Error1` |
| Test | the behavior proved | `rejects_negative_amounts` | `test1`, `test_parse` |

## Rename completely, and never by accident

- A rename covers every place the term appears: rust-analyzer's rename for the code, then a
  search for the old word in strings, comments, docs, config keys, log fields and test names,
  which no tool renames.
- Renaming a field of a type that is serialized changes the JSON, TOML or database column it
  reads. Keep the stored name with `#[serde(rename = "old_name")]`, or migrate the data in the same
  change.
- Renaming a `pub` item breaks callers. In a published library, keep the old name for a release
  as a one-line wrapper marked `#[deprecated(note = "renamed to fetch_account")]`.
- Rename only what the task touches. A rename across the codebase is its own change, proposed
  first: it rewrites files other work is editing.
