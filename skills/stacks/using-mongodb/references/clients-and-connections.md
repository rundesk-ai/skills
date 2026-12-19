# Clients and connections

Read this when configuring a driver or ODM, when connections run out or time out, or when code runs
in serverless functions, forked workers or change streams.

## One client per process

- Create one `MongoClient` (or one Mongoose connection) when the process starts and share it. It
  holds a pool per server: `maxPoolSize` 100 and `minPoolSize` 0 by default, plus monitoring
  connections to each server.
- A client per request opens and authenticates connections on every call and can exhaust the
  server's connection limit under load.
- Size `maxPoolSize` from the server's limit divided by the number of application processes, not
  from the default.

## Timeouts

| Option | Default | Set it to |
|---|---|---|
| `serverSelectionTimeoutMS` | 30000 | a few seconds for a web request, so a down cluster fails fast |
| `connectTimeoutMS` | 10000 | usually fine |
| `socketTimeoutMS` | none | above your slowest legitimate operation |
| `timeoutMS` (client-side operation timeout, newer drivers) | none | the request budget |
| `waitQueueTimeoutMS` | none | so requests fail instead of queueing forever on a full pool |

Put `maxTimeMS` on expensive queries too, so the server stops working on a query the client has
given up on.

## Serverless

Create the client outside the handler so warm invocations reuse it, and set `maxIdleTimeMS` (for
example 60000) so idle connections close. Each concurrent function instance holds its own pool, so
a burst of instances multiplies connections.

## Forked and threaded processes

- PyMongo clients are thread-safe. They are not fork-safe: create a new client in each child after
  `fork()` (Gunicorn and Celery workers included); a client inherited across a fork can deadlock.
- Each open change stream holds a pool connection for as long as it is open. Keep `maxPoolSize`
  above the number of streams a process opens.

## Connection strings

- `mongodb+srv://` turns TLS on by default; plain `mongodb://` doesn't, so add `tls=true`.
- `authSource` defaults to `admin` when credentials are given; set it when the user lives in
  another database.
- `retryWrites=true` and `retryReads=true` are driver defaults; keep them.
- Keep credentials out of code and logs: read the connection string from the environment or a
  secret store, and don't print it in errors.
