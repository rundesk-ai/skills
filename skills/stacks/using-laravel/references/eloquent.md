# Eloquent Best Practices

## Use Correct Relationship Types

Use `hasMany`, `belongsTo`, `morphMany`, etc. with proper return type hints.

```php
public function comments(): HasMany
{
    return $this->hasMany(Comment::class);
}

public function author(): BelongsTo
{
    return $this->belongsTo(User::class, 'user_id');
}
```

## Use Local Scopes for Reusable Queries

Extract reusable query constraints into local scopes to avoid duplication.

Incorrect:
```php
$active = User::where('verified', true)->whereNotNull('activated_at')->get();
$articles = Article::whereHas('user', function ($q) {
    $q->where('verified', true)->whereNotNull('activated_at');
})->get();
```

Correct:
```php
#[Scope]
protected function active(Builder $query): Builder
{
    return $query->where('verified', true)->whereNotNull('activated_at');
}

// Usage
$active = User::active()->get();
$articles = Article::whereHas('user', fn ($q) => $q->active())->get();
```

## Find How a Relation Is Read Before Changing It

A relation is where "which record" is defined, so a new rule narrowing it looks like it belongs
there. But a rule inside a relation can only be a query constraint, and one that compares rows,
such as "skip it when a newer related row exists", becomes a correlated subquery: a table alias,
`whereColumn`, raw values and soft-delete checks written by hand. That cost pays off only when the
relation is eager-loaded across many parents, where the rule must run inside the one query.

Search for every reader first: property access (`->subscription`), method calls (`subscription()`),
eager loads (`with`, `load`, `loadMissing`), `whereHas`/`withCount`, and API resources or
serialization. When it is read lazily, in a few places, put the rule in a named scope and apply it
where the record is resolved; the relation stays as it was.

Incorrect: the relation is read in two services and never eager-loaded.
```php
public function subscription(): HasOne
{
    return $this->hasOne(Subscription::class)
        ->whereNotExists(fn ($q) => $q->from('cancellations as c')
            ->whereColumn('c.team_id', 'subscriptions.team_id')
            ->whereColumn('c.id', '>', 'subscriptions.id'));
}
```

Correct:
```php
#[Scope]
protected function cancelled(Builder $query): void
{
    $query->where('status', SubscriptionStatus::Cancelled);
}

// Where the service resolves it
$subscription = $team->subscription;
if ($subscription && $team->subscriptions()->cancelled()->where('id', '>', $subscription->id)->exists()) {
    $subscription = null;
}
```

When the relation is eager-loaded for a list of parents, or a measured query count or plan shows the
extra query matters, the subquery in the relation is the right tool; see
[`advanced-queries.md`](advanced-queries.md).

## Apply Global Scopes Sparingly

Global scopes silently modify every query on the model, making debugging difficult. Prefer local scopes and reserve global scopes for truly universal constraints like soft deletes or multi-tenancy.

Incorrect (global scope for a conditional filter):
```php
class PublishedScope implements Scope
{
    public function apply(Builder $builder, Model $model): void
    {
        $builder->where('published', true);
    }
}
// Now admin panels, reports, and background jobs all silently skip drafts
```

Correct (local scope you opt into):
```php
#[Scope]
protected function published(Builder $query): Builder
{
    return $query->where('published', true);
}

Post::published()->paginate(); // Explicit
Post::paginate(); // Admin sees all
```

## Define Attribute Casts

Use the `casts()` method (or `$casts` property following project convention) for automatic type conversion.

```php
protected function casts(): array
{
    return [
        'is_active' => 'boolean',
        'metadata' => 'array',
        'total' => 'decimal:2',
    ];
}
```

## Cast Date Columns Properly

Always cast date columns. Use Carbon instances in templates instead of formatting strings manually.

Incorrect:
```blade
{{ Carbon::createFromFormat('Y-d-m H-i', $order->ordered_at)->toDateString() }}
```

Correct:
```php
protected function casts(): array
{
    return [
        'ordered_at' => 'datetime',
    ];
}
```

```blade
{{ $order->ordered_at->toDateString() }}
{{ $order->ordered_at->format('m-d') }}
```

## Use `whereBelongsTo()` for Relationship Queries

Cleaner than manually specifying foreign keys.

Incorrect:
```php
Post::where('user_id', $user->id)->get();
```

Correct:
```php
Post::whereBelongsTo($user)->get();
Post::whereBelongsTo($user, 'author')->get();
```

## Keep Table References Traceable

Prefer Eloquent relationships and queries when they express the operation. In reusable application
query code, model-derived table names can reduce rename drift; ordinary literal table names are not
themselves a correctness defect.

Literal table references:
```php
DB::table('users')->where('active', true)->get();

$query->join('companies', 'companies.id', '=', 'users.company_id');

DB::select('SELECT * FROM orders WHERE status = ?', ['pending']);
```

Model-derived or Eloquent alternatives:
```php
DB::table((new User)->getTable())->where('active', true)->get();

// Even better — use Eloquent or the query builder instead of raw SQL
User::where('active', true)->get();
Order::where('status', 'pending')->get();
```

When `DB::table()` or raw joins are necessary, follow the repository's convention and keep the
reference easy to find. Do not instantiate models only to satisfy a universal style rule.

**Exception — migrations:** In migrations, hardcoded table names via `DB::table('settings')` are acceptable and preferred. Models change over time but migrations are frozen snapshots — referencing a model that is later renamed or deleted would break the migration.

## Treat Mass Operations as Eventless

Eloquent mass updates and deletes do not hydrate models, so corresponding model events do not run.

Incorrect when an observer owns required search-index behavior:

```php
Post::where('expired', true)->update(['status' => 'archived']);
```

Correct — make the bulk side effect explicit and keep the batch bounded:

```php
Post::where('expired', true)->chunkById(500, function ($posts) {
    $ids = $posts->modelKeys();
    Post::whereKey($ids)->update(['status' => 'archived']);
    SearchIndex::rebuildPosts($ids);
});
```

If correctness requires per-model events, deliberately hydrate and save each model and accept the
extra work.
