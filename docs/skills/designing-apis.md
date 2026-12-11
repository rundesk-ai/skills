---
title: designing-apis
subtitle: HTTP and REST interface design, from resources, methods and status codes to pagination, idempotency, authorization, versioning and the tested contract
intent: |
  designing-apis exists so that an HTTP API an agent designs or changes keeps the promises its
  clients already depend on, uses the meanings HTTP already defines, and is proven against a
  written contract.
---

**`designing-apis`** is the catalog's skill for designing, reviewing, documenting and evolving an
HTTP or RESTful API.[^description] An API is a contract that cannot be taken back: once a client
depends on a field, a status code or an ordering, changing that thing breaks the client, however the
server is built.[^opening] designing-apis gives an agent a working order, HTTP-semantics defaults,
compatibility rules and the evidence that proves an API meets its contract, so the design serves
clients the agent never sees.[^description][^order] The data model behind the API belongs to
[designing-databases](designing-databases.md), and the framework that serves it to the stack's own
skill.[^opening][^databases]

## Scope

designing-apis covers the interface of an HTTP API: what the resources are, what the methods and
status codes mean, what crosses the wire, and how the interface changes over time.[^opening] Its
work runs from naming the consumers through modeling resources, choosing methods, defining
representations, errors and collections, to deciding compatibility rules and proving the API against
a contract.[^order] designing-apis also covers idempotency, concurrency control, rate limits and
authorization boundaries, and the OpenAPI description an agent tests against.[^description]

## Neighboring work

designing-apis declines framework routing, consuming a third-party API inside application code,
and GraphQL, gRPC or event-stream schema design.[^description] Naming is shared:
naming-software-terms' description lists naming an endpoint, while designing-apis' naming reference
owns paths, fields, enum values and error codes, so a request to name an endpoint matches both
skills' triggers, an open overlap.[^naming-terms][^api-naming] The rest of the nearby work has one
owner each:

| Work | Owner |
|---|---|
| The relational data model behind the API | [designing-databases](designing-databases.md)[^databases] |
| Routing, controllers and serializers in a framework | the framework's skill, such as [using-laravel](using-laravel.md) or [using-django](using-django.md)[^frameworks] |
| Calling a third-party API from application code | the skill for the application's language, such as [using-python](using-python.md)[^description][^python] |
| Terms that cross the API, the code and the interface | [naming-software-terms](naming-software-terms.md)[^naming-terms] |
| A security review of the finished implementation | [senior-code-reviewer](../subagents/senior-code-reviewer.md); designing-apis' security reference covers design decisions only[^security-scope][^reviewer] |
| GraphQL, gRPC or event-stream schemas | no skill in the catalog[^description][^manifest] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | designing-apis names the API's consumers and what they need before modeling any resource, and decides the compatibility and deprecation rules before the first client exists. | [Work in this order](../../skills/design/designing-apis/SKILL.md#work-in-this-order), [evolution.md, Evolving an API](../../skills/design/designing-apis/references/evolution.md#evolving-an-api) | [validation](../../bench/designing-apis/validation.md) API-W07 |
| R2 | designing-apis keeps every state change off the safe methods and maps each operation to the method whose documented semantics match it. | [Let HTTP mean what it already means](../../skills/design/designing-apis/SKILL.md#let-http-mean-what-it-already-means), [resources-and-methods.md, Choose the method by its documented properties](../../skills/design/designing-apis/references/resources-and-methods.md#choose-the-method-by-its-documented-properties) | [validation](../../bench/designing-apis/validation.md) API-W01 |
| R3 | designing-apis returns the status code that matches each outcome, never `200` with an error body, and uses one error format for every failure, with the machine-readable code apart from the human-readable message. | [Prefer failure-preventing replacements](../../skills/design/designing-apis/SKILL.md#prefer-failure-preventing-replacements), [resources-and-methods.md, Pick the status code that matches the outcome](../../skills/design/designing-apis/references/resources-and-methods.md#pick-the-status-code-that-matches-the-outcome), [payloads-and-errors.md, Use one error format everywhere](../../skills/design/designing-apis/references/payloads-and-errors.md#use-one-error-format-everywhere) | [validation](../../bench/designing-apis/validation.md) API-W02 |
| R4 | designing-apis names resources in paths and lets the method supply the verb, with one case convention across the API and error codes that name the domain condition. | [naming.md, Name the meaning, and let the method supply the verb](../../skills/design/designing-apis/references/naming.md#name-the-meaning-and-let-the-method-supply-the-verb), [naming.md, Error codes are the part clients branch on](../../skills/design/designing-apis/references/naming.md#error-codes-are-the-part-clients-branch-on) | [validation](../../bench/designing-apis/validation.md) API-W03 |
| R5 | designing-apis returns an explicit representation and accepts an explicit set of writable fields, never the whole record in either direction. | [Prefer failure-preventing replacements](../../skills/design/designing-apis/SKILL.md#prefer-failure-preventing-replacements), [payloads-and-errors.md, Give every payload room to grow](../../skills/design/designing-apis/references/payloads-and-errors.md#give-every-payload-room-to-grow) | Not yet measured |
| R6 | designing-apis bounds every collection with a default and a maximum page size, and prefers keyset pagination over offsets, stating the reason when offsets are chosen. | [collections.md, Bound every collection from the first release](../../skills/design/designing-apis/references/collections.md#bound-every-collection-from-the-first-release), [collections.md, Prefer keyset pagination over offsets](../../skills/design/designing-apis/references/collections.md#prefer-keyset-pagination-over-offsets) | [validation](../../bench/designing-apis/validation.md) API-W08 |
| R7 | designing-apis makes a retried non-idempotent write safe with an idempotency key scoped to the caller, storing the response, with a stated rule for a repeated key with a different body. | [reliability.md, Make unsafe writes safely repeatable](../../skills/design/designing-apis/references/reliability.md#make-unsafe-writes-safely-repeatable) | [validation](../../bench/designing-apis/validation.md) API-W05 |
| R8 | designing-apis checks on every request that the caller may reach the object it names, deriving the scope from the token rather than checking afterwards. | [security.md, Authorize every object, on every request](../../skills/design/designing-apis/references/security.md#authorize-every-object-on-every-request) | [validation](../../bench/designing-apis/validation.md) API-W09 |
| R9 | designing-apis treats renaming, removing or changing the meaning of a published name as breaking, ships the replacement first, signals the deprecation, waits a published window, then removes, and never repurposes an old name. | [evolution.md, Know what is actually breaking](../../skills/design/designing-apis/references/evolution.md#know-what-is-actually-breaking), [evolution.md, Deprecate on a published schedule, not by surprise](../../skills/design/designing-apis/references/evolution.md#deprecate-on-a-published-schedule-not-by-surprise), [naming.md, Renaming a published name is a versioned change](../../skills/design/designing-apis/references/naming.md#renaming-a-published-name-is-a-versioned-change) | [validation](../../bench/designing-apis/validation.md) API-W04 |
| R10 | designing-apis writes the contract in a machine-readable description, validated in CI, with responses and documented failures asserted against it, and does not accept a well-formed description as proof that the API conforms. | [Work in this order](../../skills/design/designing-apis/SKILL.md#work-in-this-order), [contracts-and-docs.md, Prove the implementation against the contract](../../skills/design/designing-apis/references/contracts-and-docs.md#prove-the-implementation-against-the-contract) | [validation](../../bench/designing-apis/validation.md) API-W06 |
| R11 | designing-apis follows an existing API's conventions, deviating only for a correctness, security, compatibility or data-integrity defect and saying so, and reports each finding with its location, reason, fix and check, labeling specification and security defects apart from house style. | [Follow the repository before following this skill](../../skills/design/designing-apis/SKILL.md#follow-the-repository-before-following-this-skill), [Report findings as evidence](../../skills/design/designing-apis/SKILL.md#report-findings-as-evidence) | Not yet measured |
| R12 | designing-apis loads for HTTP and REST interface design, including a report that clients keep getting duplicate charges when the network drops and adding a field to a published response, and stays out of GraphQL schemas, controller code and consuming a third-party API. | [SKILL.md description](../../skills/design/designing-apis/SKILL.md) | [validation](../../bench/designing-apis/validation.md) API-T01, API-T02, API-T03, API-T04, API-T05 and API-T06 |

## Protected requirements

designing-apis protects four requirements: a security rule, a data-integrity guard, and two traps
the skill teaches.

- **R8, object-level authorization.** security.md gives the reason: an endpoint that checks who the
  caller is and not what the caller may reach is the most common API vulnerability, and deriving
  the scope from the token cannot be forgotten on a new endpoint.
- **R7, safe retries of unsafe writes.** reliability.md gives the reason: a client that times out
  retries, and a retried non-idempotent payment charges the card twice.
- **R2, no state change behind a safe method.** resources-and-methods.md gives the reason: caches,
  prefetchers and crawlers may issue a `GET` without user intent, so `GET /orders/42/cancel` is an
  endpoint that fires by itself.
- **R9, breaking changes staged and names never repurposed.** evolution.md gives the reason: a
  repurposed name is the one change no client can detect until it is already producing wrong
  results.

## Benchmark history

designing-apis' results are listed in [Benchmark history](../reports/benchmarks.md#designing-apis);
no benchmark has been recorded, and its validation record marks no case as passed.[^validation]

## Known gaps

designing-apis has never been run against its cases: the validation record lists every trigger and
workflow case as pending on Claude Code and not run on Codex, and names API-T03, API-T04 and API-T05
as the exclusion cases most likely to misfire.[^validation] R5 and R11 are marked Not yet measured,
because no case grades the explicit representation and writable set, the repository-convention rule
or the evidence format of a finding. R3's single error format is untested: API-W02 grades the status
code alone. API-W07 expects the agent to stop and name an unknown caller, a stop R1's cited sections do
not instruct. No case runs against a live API.[^validation] No case grades the security
reference's rules for issued keys, access records, a second way into an operation, a named
permission, an image bounded before decoding or a stored third-party payload.[^validation]

[^description]: [SKILL.md, description](../../skills/design/designing-apis/SKILL.md) loads the skill
    for designing, reviewing, documenting or evolving an HTTP or RESTful API, and declines framework
    routing, consuming another API in application code, and GraphQL, gRPC or event-stream schemas.
[^opening]: [SKILL.md, opening](../../skills/design/designing-apis/SKILL.md#design-apis) calls an API
    a contract that cannot be taken back, limits the skill to the interface, and leaves the framework
    and the data model behind it to others.
[^order]: [SKILL.md, Work in this order](../../skills/design/designing-apis/SKILL.md#work-in-this-order)
    runs from naming the consumers to writing a testable contract and proving the API against it.
[^api-naming]: [naming.md](../../skills/design/designing-apis/references/naming.md#naming-an-api)
    names paths, fields, enum values and error codes as a published vocabulary.
[^security-scope]: [security.md, opening](../../skills/design/designing-apis/references/security.md#api-security-boundaries)
    covers the design decisions and says it does not replace a security review.
[^validation]: [validation.md](../../bench/designing-apis/validation.md) lists trigger cases API-T01
    to API-T06 and workflow cases API-W01 to API-W09, records Claude Code as pending and Codex as not
    run, marks no case passed, and names API-T03 to API-T05 as the likeliest misfires.
[^databases]: [designing-databases' SKILL.md](../../skills/design/designing-databases/SKILL.md) loads
    for shaping or reviewing a relational data model before or across engine choice.
[^frameworks]: [using-laravel's SKILL.md](../../skills/stacks/using-laravel/SKILL.md) loads for
    Laravel controllers and routing, and [using-django's SKILL.md](../../skills/stacks/using-django/SKILL.md)
    for Django and Django REST Framework serializers and permissions.
[^python]: [using-python's SKILL.md](../../skills/stacks/using-python/SKILL.md) loads for writing and
    reviewing Python code.
[^naming-terms]: [naming-software-terms' SKILL.md](../../skills/development/naming-software-terms/SKILL.md)
    loads for naming a field, table, endpoint, event or status and for one term per concept across
    layers.
[^reviewer]: [senior-code-reviewer.md](../../subagents/senior-code-reviewer.md) reviews a change for
    bugs, security, data integrity and regressions, ending in a verdict.
[^manifest]: [`manifest.json`](../../manifest.json) lists no skill for GraphQL, gRPC or event-stream
    schema design.
