# Conventions & Style

The application's established naming, helpers, constructor style, and file placement take
precedence over this reference. Laravel permits several valid styles; do not introduce a second
dialect for cosmetic preference. Run the repository's configured formatter, commonly Pint.

## Follow Laravel Naming Conventions

| What | Convention | Good | Bad |
|------|-----------|------|-----|
| Controller | singular | `ArticleController` | `ArticlesController` |
| Model | singular | `User` | `Users` |
| Table | plural, snake_case | `article_comments` | `articleComments` |
| Pivot table | singular alphabetical | `article_user` | `user_article` |
| Column | snake_case, no model name | `meta_title` | `article_meta_title` |
| Foreign key | singular model + `_id` | `article_id` | `articles_id` |
| Route | plural | `articles/1` | `article/1` |
| Route name | snake_case with dots | `users.show_active` | `users.show-active` |
| Method | camelCase | `activeUsers` | `active_users` |
| Variable | camelCase | `$articlesWithAuthor` | `$articles_with_author` |
| Collection | descriptive, plural | `$activeUsers` | `$data` |
| Object | descriptive, singular | `$activeUser` | `$users` |
| View | kebab-case | `show-filtered.blade.php` | `showFiltered.blade.php` |
| Config | snake_case | `google_calendar.php` | `googleCalendar.php` |
| Enum | singular | `UserType` | `UserTypes` |

## Name Methods the Way Laravel Does

Laravel's own APIs read as sentences at the call site, and code that names its methods the same way
reads as part of the framework. Match the receiver: the method adds only what the receiver does not
already say.

| What | Laravel's form | Good | Bad |
|------|----------------|------|-----|
| Query scope | the condition, as an adjective or state | `Order::paid()->latest()->get()` | `Order::filterByPaidStatus()` |
| Model action | a verb on the model, for the domain event | `$invoice->markAsPaid()`, `$order->ship()` | `InvoiceHelper::setPaidStatus($invoice)` |
| Predicate | `is`/`has`/`can` plus the state | `$invoice->isPaid()`, `$user->hasVerifiedEmail()` | `$invoice->checkPaid()` |
| Opposite check | its own name, as Laravel pairs them | `exists`/`missing`, `allows`/`denies`, `filled`/`blank`, each exactly the other's negation | `! $disk->exists($path)` repeated at every caller |
| Relationship | the related model, singular or plural by cardinality | `$order->customer`, `$order->lineItems` | `$order->getCustomerRelation()` |
| Accessor | the attribute as a noun | `$order->total_with_vat_cents` | `$order->getComputedTotal()` |

Builders follow the prefix grammar of the HTTP client (`PendingRequest`): `with`/`without` add or
drop one thing, `as` sets the format, a plain verb sets one setting, and an action verb ends the
chain. A class of your own that builds something takes the same prefixes:

```php
// Incorrect: `with` sets a number, and `go` names nothing.
$report->withLimit(50)->setFormatCsv()->go();

// Correct: a plain verb sets one setting, `as` sets the format, the action ends the chain.
$report->limit(50)->asCsv()->send($recipient);
```

A static constructor names what it builds, as `Limit::perMinute(60)` and `Limit::none()` do, and a
driver is named for itself, as `Storage::disk('s3')` and `Mail::mailer('ses')` are. Never name a
static method that returns a new instance of its own class `with*`, which reads as a setter; a facade
call such as `Http::withToken()` is different, because it starts a builder and adds to it. Check a new class name against Laravel's own
nouns before using it: `Batch`, `Pipeline`, `Manager`, `Guard` and `Channel` already mean something
to every Laravel reader.

## Prefer Shorter Readable Syntax

Prefer the shorter form only when it remains clearer in the surrounding code. Request magic
properties and service-location helpers are not automatic improvements.

| Verbose | Shorter |
|---------|---------|
| `Session::get('cart')` | `session('cart')` |
| `$request->session()->get('cart')` | `session('cart')` |
| `$request->input('name')` | `$request->name` |
| `return Redirect::back()` | `return back()` |
| `Carbon::now()` | `now()` |
| `App::make('Class')` | `app('Class')` |
| `->where('column', '=', 1)` | `->where('column', 1)` |
| `->orderBy('created_at', 'desc')` | `->latest()` |
| `->orderBy('created_at', 'asc')` | `->oldest()` |
| `->first()->name` | `->value('name')` |

## Use Laravel String & Array Helpers

Laravel provides `Str`, `Arr`, `Number`, and `Uri` helper classes that can be more readable,
chainable, and UTF-8 safe than raw PHP functions.

Use these helpers when they clarify semantics or provide needed UTF-8, formatting, or URI behavior.
Do not mechanically replace clear PHP, and verify newer helpers against the installed version.

Strings — use `Str` and fluent `Str::of()` over raw PHP:
```php
// Incorrect
$slug = strtolower(str_replace(' ', '-', $title));
$short = substr($text, 0, 100) . '...';
$class = substr(strrchr('App\Models\User', '\\'), 1);

// Correct
$slug = Str::slug($title);
$short = Str::limit($text, 100);
$class = class_basename('App\Models\User');
```

Fluent strings — chain operations for complex transformations:
```php
// Incorrect
$result = strtolower(trim(str_replace('_', '-', $input)));

// Correct
$result = Str::of($input)->trim()->replace('_', '-')->lower();
```

Key `Str` methods to prefer: `Str::slug()`, `Str::limit()`, `Str::contains()`, `Str::before()`, `Str::after()`, `Str::between()`, `Str::camel()`, `Str::snake()`, `Str::kebab()`, `Str::headline()`, `Str::squish()`, `Str::mask()`, `Str::uuid()`, `Str::ulid()`, `Str::random()`, `Str::is()`.

Arrays — use `Arr` over raw PHP:
```php
// Incorrect
$name = isset($array['user']['name']) ? $array['user']['name'] : 'default';

// Correct
$name = Arr::get($array, 'user.name', 'default');
```

Key `Arr` methods: `Arr::get()`, `Arr::has()`, `Arr::only()`, `Arr::except()`, `Arr::first()`, `Arr::flatten()`, `Arr::pluck()`, `Arr::where()`, `Arr::wrap()`.

`Arr::get()` parses dots as paths. Index the owning array directly when a literal key itself contains
a dot.

Numbers — use `Number` for display formatting:
```php
Number::format(1000000);          // "1,000,000"
Number::currency(1500, 'USD');    // "$1,500.00"
Number::abbreviate(1000000);      // "1M"
Number::fileSize(1024 * 1024);    // "1 MB"
Number::percentage(75.5);         // "75.5%"
```

URIs — use `Uri` for URL manipulation:
```php
$uri = Uri::of('https://example.com/search')
    ->withQuery(['q' => 'laravel', 'page' => 1]);
```

Use `$request->string('name')` to get a fluent `Stringable` directly from request input for immediate chaining.

Consult the documentation for the installed version for the full list of available methods — these
helpers are extensive.

## No Inline JS/CSS in Blade

Follow the application's established asset and component boundary. Keep substantial page behavior
out of scattered inline JS/CSS, and do not put HTML in domain PHP classes.

Incorrect:
```blade
let article = `{{ json_encode($article) }}`;
```

Correct:
```blade
<button class="js-fav-article" data-article='@json($article)'>{{ $article->name }}</button>
```

Pass data to JS via data attributes or use a dedicated PHP-to-JS package.

## No Unnecessary Comments

Code should be readable on its own. Use descriptive method and variable names instead of comments.
Comment non-obvious constraints and reasons that names cannot express. Avoid comments that only
narrate the syntax; configuration files are not the only valid place for useful rationale.

Incorrect:
```php
// Check if there are any joins
if (count((array) $builder->getQuery()->joins) > 0)
```

Correct:
```php
if ($this->hasJoins())
```
