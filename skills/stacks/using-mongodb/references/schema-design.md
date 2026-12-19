# Schema design

Read this when designing a collection, deciding between embedding and referencing, changing a
document's shape, or adding validation.

## Embed or reference

Start from the queries listed in the work's second step. Data read together is stored together.

| Embed when | Reference when |
|---|---|
| The child is read with the parent almost every time | The child is read or queried on its own |
| The child list has a known, small upper bound | The list grows with time or usage |
| The child belongs to one parent | Many parents share it (many-to-many) |
| The child rarely changes | A copy would need updating in many documents |

Embedding is also what makes most writes atomic without a transaction: one document, one update.

## Anti-patterns

- **Unbounded arrays.** Comments, events or log lines pushed onto one document. Symptom: slow
  updates and index maintenance, then a write fails at 16 MiB. Replacement: keep the newest N in the
  document (`$push` with `$each` and `$slice: -N`) and the full list in its own collection. Proof:
  the largest documents, found with `{ $project: { size: { $bsonSize: "$$ROOT" } } }` and a
  descending sort, stay well below the limit.
- **A collection per tenant, day or user.** Each collection has its own `_id` index and storage
  files. Replacement: one collection with a `tenantId` or date field, indexed.
- **Bloated documents.** Large, rarely read fields (a full HTML body, a history blob) on documents
  read constantly. Symptom: the working set no longer fits in memory and reads hit disk.
  Replacement: move the cold fields to a second collection keyed by the same `_id`.
- **Splitting data that is always read together.** Every page load runs several `$lookup`s or
  queries. Replacement: embed, or copy the few fields the page needs (the extended-reference
  pattern) and accept updating the copies when they change.
- **Case-insensitive lookups with a regex.** See indexes-and-queries.md, Regex and collation.

## Patterns worth knowing

| Pattern | Use it for |
|---|---|
| Subset | Embed the top N items, keep the rest elsewhere |
| Extended reference | Copy a referenced document's few, stable fields to skip a join |
| Computed | Store a total or count updated on write instead of computing it on every read |
| Bucket | Group many small time-ordered readings into one document per period; time series collections do this for you |
| Outlier | Handle the rare huge case (a celebrity's followers) in an overflow document, not by reshaping every document |
| Attribute | Turn many sparse, similarly typed fields into an array of `{k, v}` that one index covers |
| Schema versioning | A `schemaVersion` field so old and new shapes can live side by side during a migration |

## Limits

- 16 MiB per document; store larger files with GridFS or in object storage with a reference.
- 100 levels of nesting.
- 64 indexes per collection, 32 fields per compound index.
- `_id` is unique and immutable, and can't be an array, a regex or undefined.
- Field names may contain `.` and `$` but many operators and tools treat them as paths or operators;
  avoid both.
- An `ObjectId` starts with a seconds timestamp, so sorting by `_id` is only roughly insertion
  order.

## Validation

Add a validator once the shape is settled. On a live database, adding or changing one is a
production change that needs a person's approval, after the check for invalid documents below.

```js
db.runCommand({
  collMod: "orders",
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["customerId", "total", "status"],
    properties: {
      total: { bsonType: "decimal" },
      status: { enum: ["pending", "paid", "shipped"] }
    }
  }},
  validationLevel: "strict",     // default; checks every insert and update
  validationAction: "error"      // default; "warn" only logs
})
```

- Before tightening a validator, find the documents that would fail it, with the schema in a
  variable: `db.orders.find({ $nor: [ { $jsonSchema: schema } ] })`. Documents already invalid stay in the
  collection, and their next update fails under `strict`; `moderate` skips updates to them.
- `validationLevel: "constraint"` (9.0+) scans every existing document and guarantees they all
  match. `validationAction: "errorAndLog"` is new in 8.1; a collection using it must be set back to
  `error` or `warn` before the server can be downgraded.
- Mongoose validation runs in the application on `save()`. Update validators run only with
  `runValidators: true`, and `unique: true` only creates an index; it is not a validator.
