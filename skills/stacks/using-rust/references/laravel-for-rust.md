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

Then a maintained crate for what it does not cover. Write your own only when it fits the business
better or stays small to maintain, and say why in the reply.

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

In a workspace of several apps, code moves into a shared crate only when a second app needs it,
and the shared crate holds no HTTP types.

## Keep each layer to its job

- **A handler takes a validated request, makes one service call and returns a response.** It holds
  no business rule, because a rule in a handler can be tested only through an HTTP request.
- **Validation and authorization live on the input struct,** as a Form Request does. Every validated
  type must declare `anyone`, `authenticated` or `authorize(PostPolicy::update, route("post"))`, or
  it does not compile. Put `Valid<T>` last in the handler's arguments.
- **A policy method is a plain function** returning `bool` or `Access`. The docs show no gate API,
  so an ability with no model gets its own policy (`AdminPolicy`).
- **Shape JSON with a resource struct,** never by serializing the model, so a new column cannot
  leak into a response.
- **A rule is a pure function in `services/<domain>/`** (or a `rules` module) that takes its facts
  as arguments: no query, no `laravel::now()`, no `config()`. The service loads, calls the rule and
  writes. Read the time with `laravel::now()` at the edge and pass it in, so tests can freeze it.
- **Queue mail and notifications** (`mail::to(&user).queue(..)`) rather than sending inside the
  request, and use `laravel::task` instead of `tokio::spawn`.

## Check each API name in the shipped docs

Models write framework code from Laravel's PHP names or plain axum, and it fails to compile. Search
the locked version's `docs/` for every attribute, method and assertion before using it. The 0.4
forms agents most often get wrong:

| Wrong | 0.4 |
|---|---|
| `#[derive(Validate)]`, `Validated<T>`, `Json<T>` for input | `#[laravel::input]` struct, `Valid<T>` argument |
| `#[authorize(..)]`, `length(max = 500)` | `#[validate(authorize(OrderPolicy::refund, route("order")))]`, `max_length(500)` |
| `Path<i64>` then a load | the model as an argument: `order: Order` (route binding) |
| `.where_eq(..)`, `Order::where_x(..)` | `Order::query().filter(Order::user_id.eq(id)).get().await?` |
| `.sum(col, tx)` returning `i64` | `db::table("refunds").filter(col("order_id").eq(id)).sum("amount_cents").await?`, an `Option<Decimal>` |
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
