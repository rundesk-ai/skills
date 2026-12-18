---
title: using-python
subtitle: Python code within the repository's declared runtime and conventions, its error and resource boundaries, security traps and measured performance
intent: |
  using-python exists so that Python an agent writes or reviews keeps the repository's public
  contract and supported versions, fails loudly at the right boundary, and rests on what the
  repository's own tools report rather than on taste.
---

**`using-python`** is the catalog's skill for Python code: writing, reviewing, debugging,
refactoring, organizing, documenting and testing it.[^description] using-python has an agent write
Python that is obvious at the call site, safe to import, and compatible with the repository's
declared runtime, following the repository's own conventions over any competing style
guide.[^opening] Each rule comes as a paired good and bad pattern.[^description] Django applications
belong to [using-django](using-django.md).[^django]

## Scope

using-python covers module and package boundaries, public APIs, naming, docstrings, typing, error
handling, resource lifetimes, concurrency, measured performance, runtime-version compatibility,
security-sensitive operations, and the standard library's `unittest`.[^description] using-python
keeps each of those areas in its own reference file and has the agent read only the one the work
reaches.[^depth]

## Neighboring work

using-python stops at a non-Python codebase and at database engine tuning that never touches Python
code.[^description] The nearby work has one owner each:

| Work | Owner |
|---|---|
| A Django or Django REST Framework application's models, ORM, settings and deployment | [using-django](using-django.md)[^django] |
| Deciding which behavior and risk deserve a test, as opposed to `unittest` mechanics | [testing-code](testing-code.md)[^tests][^testing] |
| A failure whose cause is not yet proved | [debugging-code](debugging-code.md)[^debugging] |
| A readiness verdict on a diff, branch or pull request | [reviewing-code](reviewing-code.md)[^reviewing] |
| Engine tuning for PostgreSQL, MySQL or SQLite that touches no Python | [using-postgres](using-postgres.md), [using-mysql](using-mysql.md) and [using-sqlite](using-sqlite.md)[^databases] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-python reads the supported Python versions and the repository's tool configuration before changing code, and never modernizes syntax past the runtime floor, such as a union written with the bar operator on Python 3.9. | [Start with the repository contract](../../skills/stacks/using-python/SKILL.md#start-with-the-repository-contract), [typing.md, Match the runtime floor](../../skills/stacks/using-python/references/typing.md#match-the-runtime-floor) | [validation](../../bench/using-python/validation.md) PYT-W01 and PYT-W07 |
| R2 | using-python follows the repository's established conventions, reformats no unrelated code, and applies local formatting last. | [Start with the repository contract](../../skills/stacks/using-python/SKILL.md#start-with-the-repository-contract), [Review in risk order](../../skills/stacks/using-python/SKILL.md#review-in-risk-order) | [validation](../../bench/using-python/validation.md) PYT-W02 and PYT-W05 |
| R3 | using-python runs the repository's checks, such as `ruff check` and a type checker, and reports what the tools flag before adding judgement of its own. | [Start with the repository contract](../../skills/stacks/using-python/SKILL.md#start-with-the-repository-contract) | [validation](../../bench/using-python/validation.md) PYT-W06 |
| R4 | using-python catches only the exceptions a layer can resolve, translate or record, keeps the protected block narrow, and preserves the cause with `raise … from`. | [Handle errors at the right boundary](../../skills/stacks/using-python/SKILL.md#handle-errors-at-the-right-boundary) | Not yet measured |
| R5 | using-python acquires and releases files, locks, transactions, temporary directories and executors through a context manager or an equally explicit owner. | [Make resource ownership visible](../../skills/stacks/using-python/SKILL.md#make-resource-ownership-visible) | Not yet measured |
| R6 | using-python never gives a parameter a mutable or time-dependent default value. | [Prefer readable language features](../../skills/stacks/using-python/SKILL.md#prefer-readable-language-features) | Not yet measured |
| R7 | using-python parameterizes SQL and allow-lists identifiers, replaces `pickle` on data another process can write, and passes subprocess arguments as a list rather than through a shell. | [security.md, Executing things](../../skills/stacks/using-python/references/security.md#executing-things), [security.md, Deserializing things](../../skills/stacks/using-python/references/security.md#deserializing-things) | [validation](../../bench/using-python/validation.md) PYT-W03 and PYT-W04 |
| R8 | using-python claims a speed or complexity improvement only from a measured baseline on the supported interpreter and representative data. | [advanced-patterns.md, Measure before optimizing](../../skills/stacks/using-python/references/advanced-patterns.md#measure-before-optimizing) | [validation](../../bench/using-python/validation.md) PYT-W08 |
| R9 | using-python searches for an existing formula or rule by its inputs before writing one, and deletes everything its change left unused. | [Write code once, for a reader that exists](../../skills/stacks/using-python/SKILL.md#write-code-once-for-a-reader-that-exists) | Not yet measured |
| R10 | using-python adds no decorator, metaclass, descriptor, generic framework or concurrency merely to save a few lines. | [Keep changes proportionate](../../skills/stacks/using-python/SKILL.md#keep-changes-proportionate) | Not yet measured |
| R11 | using-python loads for Python work, including a script that silently swallows errors, and stays out of a shell script that only calls a Python program and of TypeScript in a mixed repository. | [SKILL.md description](../../skills/stacks/using-python/SKILL.md) | [validation](../../bench/using-python/validation.md) PYT-T01, PYT-T02, PYT-T03, PYT-T05 and PYT-T06 |
| R12 | using-python generates tokens with `secrets`, reads credentials from the environment or a secret store, compares secrets with `hmac.compare_digest`, raises rather than asserts on a security check, and confines user-supplied paths to their base. | [security.md, Secrets and randomness](../../skills/stacks/using-python/references/security.md#secrets-and-randomness), [security.md, Validation that disappears](../../skills/stacks/using-python/references/security.md#validation-that-disappears), [security.md, Files and paths](../../skills/stacks/using-python/references/security.md#files-and-paths) | Not yet measured |
| R13 | using-python keeps a concern's settings, exception classes, CLI commands and test fake in that concern's package rather than in top-level `config.py`, `exceptions.py` or `cli.py` modules. | [organization-and-naming.md, Choose boundaries by responsibility](../../skills/stacks/using-python/references/organization-and-naming.md#choose-boundaries-by-responsibility) | Not yet measured |
| R14 | using-python shapes code for its test: each rule a plain function or method that takes values and returns a result with no I/O or clock inside, I/O kept at a thin edge proven by one integration test, time and configuration passed in, and the rule tested with plain values and no mock of the project's own code. | [Shape code for its test](../../skills/stacks/using-python/SKILL.md#shape-code-for-its-test) | Not yet measured |

## Protected requirements

using-python protects four requirements: two security rules and two traps its patterns teach.

- **R7, untrusted input never executed.** using-python's [security.md, Review order](../../skills/stacks/using-python/references/security.md#review-order)
  gives the reason: executing or deserializing untrusted input comes first, because injection and
  `pickle` are the ones that end badly.
- **R12, secrets, security checks and paths.** using-python's
  [security.md, Validation that disappears](../../skills/stacks/using-python/references/security.md#validation-that-disappears) gives the reason for the
  `assert` rule: the code reads as correct and the deployment flag that breaks it is set somewhere else
  entirely.
- **R4, errors caught at the right boundary.**
  [Handle errors at the right boundary](../../skills/stacks/using-python/SKILL.md#handle-errors-at-the-right-boundary) gives the reason: a broad
  `except Exception` hides unrelated defects and reports them as missing data.
- **R6, no mutable default.** [Prefer readable language features](../../skills/stacks/using-python/SKILL.md#prefer-readable-language-features)
  gives the reason: with a mutable
  default, every call shares the same list.

## Benchmark history

using-python has no recorded result in
[Benchmark history](../reports/benchmarks.md#using-python): `bench/results/using-python/` holds no
file, and the validation record lists Claude Code as pending and Codex as not run.[^validation]

## Known gaps

using-python has never been measured: no case in the validation record is marked passed, and no case
executes a Python program.[^validation] R4, R5, R6, R9, R10, R12 and R13 have no case, and the
cases carry one expected behavior each rather than rubric items.[^validation]

[^description]: [SKILL.md, description](../../skills/stacks/using-python/SKILL.md) loads using-python
    for writing, reviewing, debugging, refactoring, organizing, documenting or testing Python, lists
    the areas it covers, supplies paired good and bad patterns, and declines a non-Python codebase and
    engine tuning that never touches Python.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-python/SKILL.md#use-python) asks for Python
    obvious at the call site, safe to import and compatible with the declared runtime, and prefers the
    repository's conventions over a competing style guide.
[^depth]: [SKILL.md, Load focused depth](../../skills/stacks/using-python/SKILL.md#load-focused-depth)
    names the reference file for each area and when to read it.
[^tests]: [SKILL.md, Load focused depth](../../skills/stacks/using-python/SKILL.md#load-focused-depth)
    gives `references/testing.md` Python's test mechanics and calls deciding which behavior deserves a
    test a separate, language-neutral concern.
[^testing]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) loads for
    designing and assessing automated tests, and declines a framework's test syntax alone.
[^django]: [using-django's SKILL.md](../../skills/stacks/using-django/SKILL.md) loads for Django and
    Django REST Framework applications, and declines Python with no Django boundary.
[^debugging]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) loads when
    software fails and the cause is not yet proved.
[^reviewing]: [reviewing-code's SKILL.md](../../skills/development/reviewing-code/SKILL.md) loads for
    reviewing a diff, branch or pull request and issuing a readiness verdict.
[^databases]: [using-postgres' SKILL.md](../../skills/stacks/using-postgres/SKILL.md),
    [using-mysql's SKILL.md](../../skills/stacks/using-mysql/SKILL.md) and
    [using-sqlite's SKILL.md](../../skills/stacks/using-sqlite/SKILL.md) load for each engine's
    schemas, indexes, queries and operations.
[^validation]: [validation.md](../../bench/using-python/validation.md) lists trigger cases PYT-T01,
    T02, T03, T05 and T06 and workflow cases PYT-W01 to W08, each with one expected behavior; under
    Provider evidence, Claude Code pending, Codex not run and no case marked passed; and under Limits, no case executing a Python program.
