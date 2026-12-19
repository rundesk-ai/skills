# Query safety

Read this when a filter is built from variables or request data, when an update or delete could
match more than intended, or when reviewing code for NoSQL injection.

## Missing values in filters

The Node driver handles `undefined` in two ways, both dangerous in a filter:

| Driver setting | `{ email: undefined }` becomes | What it matches |
|---|---|---|
| default | `{ email: null }` | every document where `email` is null **or missing** |
| `ignoreUndefined: true` | `{}` | every document |

A test against MongoDB 8.0 with Node driver 7.10 confirmed both: the default matched the one
document without an email, and with `ignoreUndefined` a `deleteMany` removed all three documents.

- Validate every value that goes into an update or delete filter before the call; throw when one is
  `undefined`, `null` or empty and the operation isn't meant to match those.
- Wrap destructive calls so an empty filter is refused unless the caller passes an explicit flag.
- Node driver versions before 6.17.0 could wipe a document when every operator in an update was
  `undefined`; upgrade.
- Other drivers have their own rules for missing values (`None` in PyMongo is `null`); check the
  driver's behavior rather than assuming.

## Mongoose filters

- Mongoose 6 defaulted `strictQuery` to `true`, which silently strips filter keys that aren't in
  the schema, so a typo in a field name could turn a filter into `{}`.
- Mongoose 7 and later default `strictQuery` to `false` and send unknown keys to the server, where
  they match nothing.
- Set `strictQuery: false` explicitly. With `true`, a misspelled field is stripped and the filter
  widens, up to `{}` for a delete; with `false`, the misspelled field matches nothing. Setting it
  explicitly also keeps an upgrade from changing what filters match.

## Operator injection

- Operators arrive from JSON bodies and from query strings that parsers turn into objects or arrays:
  `?email[$ne]=x` becomes `{ email: { $ne: "x" } }` and `?email=a&email=b` becomes an array.
- Check types at the edge: `typeof password === "string"`, and reject anything else.
- Mongoose `sanitizeFilter: true` wraps any object with `$` keys in `$eq`, so it matches only
  literally; mark a deliberate operator with `mongoose.trusted()`.
- Never spread a request object into a filter (`find(req.body)`, `find({ ...req.query })`).

## Server-side JavaScript

- `$where`, `$function` and `$accumulator` run JavaScript on the server. `$where` can't use an index
  and scans the collection, and any request data in it is code injection.
- Use query operators or `$expr` instead.
- Turn server-side JavaScript off where nothing needs it: `security.javascriptEnabled: false` in the
  config file, or `--noscripting`.
