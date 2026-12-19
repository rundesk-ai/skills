# Laravel for Rust, and Laravel's layout in any Rust web service

Read this when a project depends on `laravel-rust` ("Laravel for Rust", Laravel's official Rust
framework), or when adding to or organizing a Rust web backend: its routes, handlers, models,
validation, jobs or tests. A Rust web service follows Laravel's conventions as closely as Rust
allows, so a developer who knows Laravel finds everything where they expect it.

## Find out which case you are in

- `cargo tree -i laravel-rust` (or the root `Cargo.toml`) shows whether the framework is used.
- **The framework is used:** do it the framework's way first, then the project's own rules. It is
  in beta and changes between releases before 1.0, so read the docs shipped inside the locked
  version (`$CARGO_HOME/registry/src/*/laravel-rust-<version>/docs/`), never from memory or the
  website's newest page. Pin it exactly (`=0.4.0`) and raise it one release at a time, because a
  release before 1.0 can break the API.
- **Plain axum and sqlx:** use the same folder names and layers, built from the crates in the last
  section. Never add a framework to an existing service unasked: the community crates that copy
  Laravel or Rails are pre-1.0 with few users, and swapping the ORM rewrites every query.

## Use the framework before writing your own

Laravel for Rust 0.4 already ships most of what a web service would otherwise build, each with a
page in the shipped `docs/`. A hand-written version repeats bugs the framework fixed and does not
work with its fakes and test helpers, so search the docs before writing any of these:

- validation and authorization (`#[laravel::input]`, policies), authentication, passwords,
  email verification, sessions, cookies, CSRF, rate limiting, encryption and hashing;
- queued jobs with retries, uniqueness and debounce; the scheduler; events and listeners; durable
  workflows; background tasks (`laravel::task`);
- mail, notifications, SMS and Slack; the HTTP client with its fake; caching and Redis;
- file storage, pagination, search, feature flags, logging and tracing, strings and time
  (`laravel::now()`).

For what it does not cover, use the order in `SKILL.md`: a maintained crate before your own code,
and say why in the reply when you write your own.

## Where code goes

Laravel organizes an app by kind (handlers, models, jobs), which overrides the usual
module-by-concern rule at the top level. Inside each kind, group by domain:
`services/checkout/totals.rs`, not one `services.rs`.

| Laravel | Laravel for Rust (0.4) | Holds |
|---|---|---|
| `routes/web.php`, `api.php` | `src/routes/web.rs`, `api.rs` | `pub fn routes(route: &mut Router)`; groups, `resource!(posts)` |
| Controllers | `src/http/handlers/<resource>.rs` | `index`, `create`, `store`, `show`, `edit`, `update`, `destroy` |
| Middleware | `src/http/middleware/` | `#[middleware]` async fns |
| Form Requests | the input struct, beside its handler or in `src/http/requests/` | `#[laravel::input]` with `#[validate(..)]` |
| API Resources | `src/http/resources/<resource>.rs` (no framework type) | a `#[derive(Serialize)]` struct with `From<Model>` |
| Policies | `src/policies/`, or in the model's file | `#[policy] impl PostPolicy` |
| Models, factories | `src/models/<model>.rs`, factory in the same file | `#[model]`, `#[factory(Post)]` |
| Services, actions | `src/services/<domain>/` | the business rules and the operations that call them |
| Mail, notifications | `src/mail/`, `src/notifications.rs` | mailables; notifications |
| Feature flags | `src/features.rs` | feature definitions |
| Jobs | `src/jobs/` | `#[derive(Queueable)]` with a `#[job]` impl |
| Events, listeners | `src/events/`, `src/listeners/` | `#[derive(Event)]`, `#[listener]` |
| Artisan commands, schedule | `src/console/` | `#[command("posts:publish")]`, `#[schedule::tasks]` |
| `config/*.php`, `.env` | `src/config/` | `#[derive(Section)]` structs with `#[env("KEY")]` fields |
| Migrations, seeders | `database/migrations/`, `database/seeders/` | `YYYY_MM_DD_HHMMSS_name.rs`, forward-only; `#[seeder]` |
| Service providers | `src/app.rs` | `configure()` registers routes, middleware, migrations |

The framework discovers commands, jobs, listeners, policies, seeders, `#[config::section]` files
and `#[bind]` services by attribute, but only in modules declared from `lib.rs`; a file nobody
declares is silently ignored. The only generator is
`make:migration`: create every other file by hand, in the folder above.

In a workspace of several apps, lay the crates out as
[organization](organization.md#split-crates-by-deployment-and-concern) says. The framework discovers
attributes only in the app's own crate: a library crate registers its services, commands, listeners
and scheduled tasks from a service provider that calls `app.discover(env!("CARGO_CRATE_NAME"))`,
added with `with_providers` in `src/app.rs`, as `packages.md` shows.

## Keep each layer to its job

- **A handler takes a validated request, makes one service call and returns a response.** It holds
  no business rule, because a rule in a handler can be tested only through an HTTP request.
- **Validation and authorization live on the input struct,** as a Form Request does. Every validated
  type must declare `anyone`, `authenticated` or `authorize(PostPolicy::update, route("post"))`, or
  it does not compile. Put `Valid<T>` last in the handler's arguments.
- **A policy method is a plain function** taking the user first (`Option<&User>` to let guests
  through) and returning `bool` or `Access`, or an async `laravel::Result` when it queries. The docs
  show no gate API, so an ability with no model gets its own policy (`AdminPolicy`).
- **Shape JSON with a resource struct,** never by serializing the model, so a new column cannot
  leak into a response.
- **A rule is a pure function in `services/<domain>/`** (or a `rules` module) that takes its facts
  as arguments: no query, no `laravel::now()`, no `config()`. The service loads, calls the rule and
  writes. Read the time with `laravel::now()` at the edge and pass it in, so tests can freeze it.
- **Queue mail and notifications** (`mail::to(&user).queue(..)`) rather than sending inside the
  request, and use `laravel::task` instead of `tokio::spawn`.

## Columns the framework manages

Before writing code that fills in, converts or checks a column, search the locked version's
`models.md` for it: a hand-written copy fights the framework's own and drifts from it. In 0.4 the
framework manages these, so never set or build them yourself:

- **`created_at` and `updated_at`:** `create!` and a model `insert` set both; `update!` on a model
  and model query `update`, `increment` and `decrement` refresh `updated_at`. Write
  `update!(order { status })`, never `update!(order { status, updated_at: laravel::now() })`. Pass a
  timestamp only to import history. `db::table` writes set none.
- **Primary keys:** an integer key comes from the database, `Uuid` gets a version 7 UUID and `Ulid`
  a ULID on `create`.
- **A `#[default]` column:** omit it in `create!` and read back the database's value.
- **Column conversions:** `PasswordHash` (hashed on write), `Encrypted<T>`, enum and JSON columns.
  Never hash, encrypt or serialize these by hand.
- **Loading by route:** the model as a handler argument, including `route_key` and nested scoping.
- **An invariant on every model write,** such as a slug kept in step with a title: a model hook
  (`#[model(hooks)]`), not code repeated in each service. `insert`, `upsert` and writes on a query
  skip hooks.

`deleted_at` is the exception in 0.4: `soft_deletes()` adds the column, but models do not filter on
it and there is no `with_trashed`. Search the locked version's docs again before relying on that.
While it holds:

- `delete` removes the row. Mark a row deleted with `update!(order { deleted_at: laravel::now() })`
  and restore it by setting `deleted_at` to `None`.
- Filter through one scope, `Order::not_deleted()` returning `Order::deleted_at.is_null()`, in every
  query of the model, never a condition written inline per query.
- Route binding still loads a deleted row, so deny it in the model's policy.

## Query through models, not SQL

When the project uses `laravel-rust`, write every query through the framework's models and query
builder, and write raw SQL only when the builder cannot express the query or a timing shows it is
faster. Plain axum and sqlx keep their own query functions. Typed model columns are checked when the
code compiles; raw SQL is checked only when the query runs, so a renamed column compiles and then
fails, and it is tied to one database engine. Take the first rung that does the job:

1. **A model query:** `Order::query()` with typed columns, scopes, relationships, eager loading
   (`with`), relation aggregates (`with_count`, `with_sum`), `select_column` subqueries, `join`,
   `group_by`, `chunk_by_id` and `lock_for_update`. Write through `create!`, `update!` on a model
   and the relationship methods so timestamps, hooks and events run; `insert`, `upsert` and writes
   on a query skip hooks and events, so use them only where none are needed.
2. **A `db::raw!` condition inside that query** for an engine function or operator the typed
   columns lack: `.filter(Post::votes.gt(100) & db::raw!("extract(dow from created_at) = 1"))`.
3. **`db::table("…")` into a `db::FromRow` struct** for a column subset or a computed column, such
   as a window function in `add_select([db::raw!(…)])`, which model queries cannot select, and for
   a table with no model.
4. **A whole `db::query!`** only after searching `models.md`, `model-relationships.md` and
   `queries.md` for the case, and only when the builder cannot express the query (a recursive CTE,
   say) or the raw version is measurably faster. For speed, compare both on the same data, with
   `to_sql()`, `EXPLAIN` and timings, and keep the raw one only if it is faster on a representative
   dataset in the development database. Leave a comment above it with the reason and both timings,
   and say why in the reply.

When a model query is slow, add eager loading, a relation aggregate, an index or a chunked loop
before considering raw SQL. In a review, flag every raw query that a higher rung could write.

## Check each API name in the shipped docs

Laravel's PHP names and plain axum forms do not compile here. Search the locked version's `docs/`
for every attribute, method and assertion before using it. These are the forms most often written
wrong:

| Wrong | Laravel for Rust 0.4 |
|---|---|
| `#[derive(Validate)]`, `Validated<T>`, `Json<T>` for input | `#[laravel::input]` struct, `Valid<T>` argument |
| `#[authorize(..)]`, `length(max = 500)` | `#[validate(authorize(OrderPolicy::refund, route("order")))]`, `max_length(500)` |
| `Path<i64>` then a load | the model as an argument: `order: Order` (route binding) |
| `.where_eq(..)`, `Order::where_x(..)` | `Order::query().filter(Order::user_id.eq(id)).get().await?` |
| `.sum(col, tx)` returning `i64` | `Refund::query().filter(Refund::order_id.eq(id)).sum(Refund::amount_cents).await?`, an `Option` (`i64` or `Decimal`) |
| `.dispatch(tx)` | `.dispatch().await?` |
| `.for_user(&u)`, `create!(Order { .. })` from a factory | `.for_(Order::user, &u)`, `create!(Order::factory() { .. })` |
| `mail.assert_queued::<M>(&to)` | `mail.assert_queued_to::<M>(to)` |
| `#[tokio::test]`, `app.refresh_database()` | `#[laravel::test] async fn x(app: Application)`; `refresh_database()` is set in `src/testing.rs` |

Every database and HTTP assertion is async: one without `.await` never runs and the test passes.

## Test it the framework's way

- **A rule:** a plain `#[test]` with values, no app. A sync `#[laravel::test]` with no argument
  and no `app =` is a plain test too and boots nothing. Factories have no unsaved form, so a rule
  test builds its values by hand.
- **A policy:** call it directly, `PostPolicy::update(&user, &post)`.
- **Wiring:** `#[laravel::test] async fn x(app: Application)`, one per route, command or job path.
  The project's `src/testing.rs` turns on `refresh_database()`: each test borrows a numbered copy of
  a migrated database and runs in a transaction that is never committed, and the framework
  coordinates the copies across concurrent runs with lock files.
- **Data:** `User::factory().count(3).create()`, states as factory methods, `create!(..)` overrides.
  Prefer factories to seeders.
- **Outside services:** `mail::fake`, `queue::fake`, `client::fake`, `event::fake` and the other
  fakes. Keep the returned guard bound to a variable, or the fake ends at once.
- **Time:** `app.freeze_second()` so stored timestamps compare equal; `travel_to` for a date.
- **HTTP:** `app.post("/posts").acting_as(&user).json(..)` then `assert_created()`,
  `assert_invalid(&["title"])`, `assert_forbidden()`, `assert_database_has(..)`.
- Auto-increment ids are not reset between tests, so assert on what a factory returned, never on
  `id = 1`. Another process, such as a separate worker, cannot see a test's uncommitted rows.

## Without the framework: the same layout in axum and sqlx

Keep the folder names from the table and fill them with these:

| Laravel | axum and sqlx |
|---|---|
| Routes, groups, middleware | `Router::nest` per resource in `src/routes/`; `tower-http` layers; `middleware::from_fn_with_state` |
| Form Request | a `Deserialize` struct, checked with the project's validation crate by an extractor you write (`ValidatedJson<T>`) that answers 422 |
| Policy | `policies::post::can_update(&user, &post) -> Result<(), AppError>`, called by the service |
| Model, scope | a `sqlx::FromRow` struct and one module of query functions per table; a scope is a named query function |
| API Resource | a `Serialize` struct with `From<Model>` |
| Service container, providers | one `AppState` built in `app.rs`, passed with `with_state`; `FromRef` for parts. No runtime container |
| Exception handler | one `AppError` enum implementing `IntoResponse`; handlers return `Result<_, AppError>` |
| Migrations, seeders | `sqlx migrate` files; seeding as a console subcommand |
| Artisan, scheduler, queue worker | `clap` subcommands of the same binary (`serve`, `worker`, `migrate`, `seed`) |
| Config, `.env` | a typed `Config` read from the environment once at startup and kept in `AppState` |
| Feature tests | `#[sqlx::test]` through the machine-wide lock in [tests](tests.md), calling the router with `tower::ServiceExt::oneshot` |

There are no facades or global helpers here: values reach a handler through its extractors and
`AppState`, and route model binding is a `Path<Uuid>` plus a load in the service.
