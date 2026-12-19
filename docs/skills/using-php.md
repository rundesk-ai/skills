---
title: using-php
subtitle: plain PHP outside a framework's APIs, its strict comparisons, security defaults, silent data traps, Composer and long-running workers
intent: |
  using-php exists so that PHP an agent writes or fixes compares strictly, keeps dates and money
  exact, checks every outside value where it enters, and comes back with the command output that
  proves it runs on the server's PHP.
---

**`using-php`** is the catalog's skill for PHP outside a framework's own APIs: a plain application or
script, a Composer package, a CMS plugin, or the language underneath a framework.[^description] PHP's
defaults coerce quietly, so a loose comparison or an unchecked value shows up first as a wrong row or
an open door, never as an error.[^opening] using-php gives an agent a strict default for each of those
places, the failure each default prevents, and the commands that prove a change.[^description]
Laravel's own behavior belongs to [using-laravel](using-laravel.md).[^description][^laravel]

## Scope

using-php covers writing, reviewing, debugging, upgrading and securing PHP: comparisons and types,
dates and money, arrays, strings and JSON, version upgrades and deprecations, passwords, SQL,
sessions, uploads, Composer and autoloading, PHPUnit, and long-running workers.[^description] Every
rule pairs the PHP default that fails with the code to write instead, and using-php ends on the
commands whose output proves the change.[^description]

## Neighboring work

using-php stops at Laravel framework behavior such as routing, Eloquent, queues and Blade, which
r03-near-miss tests with both skills deployed.[^description][^laravel][^near-miss] The nearby work has one owner
each:

| Work | Owner |
|---|---|
| Laravel routing, Eloquent, queues, Blade and other framework behavior | [using-laravel](using-laravel.md)[^laravel] |
| PHP-FPM, nginx and services on the Ubuntu or Debian host the code runs on | [using-ubuntu-server](using-ubuntu-server.md)[^ubuntu] |
| Tuning the MySQL or PostgreSQL engine behind the PDO calls | [using-mysql](using-mysql.md) and [using-postgres](using-postgres.md)[^databases] |
| Choosing what a test suite covers and repairing flaky or falsely green tests | [testing-code](testing-code.md)[^testing] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-php establishes the PHP version the code runs on, from `config.platform.php` and production's `php -v` rather than the `require.php` range, before using a newer function or syntax. | [Establish the target before changing code](../../skills/stacks/using-php/SKILL.md#establish-the-target-before-changing-code), [versions-and-tooling.md, Prove a change runs on the lowest target](../../skills/stacks/using-php/references/versions-and-tooling.md#prove-a-change-runs-on-the-lowest-target) | Not yet measured |
| R2 | using-php makes comparisons strict: `===`, `hash_equals` for secrets, the strict argument to `in_array` and `array_search`, and `match` instead of `switch`. | [Comparisons coerce: make them strict](../../skills/stacks/using-php/SKILL.md#comparisons-coerce-make-them-strict) | [q03-complex](../../bench/using-php/cases/q03-complex.md) result.1 |
| R3 | using-php stores passwords with `password_hash` and checks them with `password_verify`, and moves legacy `md5` or `sha1` hashes over on the next login without locking a user out. | [Security defaults](../../skills/stacks/using-php/SKILL.md#security-defaults), [security.md, Passwords](../../skills/stacks/using-php/references/security.md#passwords) | [q03-complex](../../bench/using-php/cases/q03-complex.md) result.1 and result.2 |
| R4 | using-php binds SQL values as parameters and maps column names and sort directions through an allow-list, because an identifier cannot be bound. | [Security defaults](../../skills/stacks/using-php/SKILL.md#security-defaults), [security.md, SQL through PDO](../../skills/stacks/using-php/references/security.md#sql-through-pdo) | [q03-complex](../../bench/using-php/cases/q03-complex.md) result.3 |
| R5 | using-php keeps data a client can send away from `unserialize` and from include paths: JSON with `JSON_THROW_ON_ERROR`, signed when it must round-trip, and an allow-list of pages. | [Security defaults](../../skills/stacks/using-php/SKILL.md#security-defaults), [security.md, Deserialization](../../skills/stacks/using-php/references/security.md#deserialization), [security.md, Includes, paths and uploads](../../skills/stacks/using-php/references/security.md#includes-paths-and-uploads) | [q03-complex](../../bench/using-php/cases/q03-complex.md) result.4 and result.5 |
| R6 | using-php ends every `foreach` by reference with `unset`, or writes by key, so a later loop cannot overwrite the last element. | [Data traps that never throw](../../skills/stacks/using-php/SKILL.md#data-traps-that-never-throw) | [q01-easy](../../bench/using-php/cases/q01-easy.md) result.1 and result.2 |
| R7 | using-php types dates as `DateTimeImmutable` and clamps month arithmetic to the month's last day, keeping the anchor day. | [Data traps that never throw](../../skills/stacks/using-php/SKILL.md#data-traps-that-never-throw), [dates.md, Month arithmetic overflows](../../skills/stacks/using-php/references/dates.md#month-arithmetic-overflows) | [q02-medium](../../bench/using-php/cases/q02-medium.md) result.1, result.2 and result.3 |
| R8 | using-php proves a change with a test that fails on the old code and reports the behavior, the file and the command whose output proves it. | [Prove the change](../../skills/stacks/using-php/SKILL.md#prove-the-change), [security.md, Security](../../skills/stacks/using-php/references/security.md#security) | [q01-easy](../../bench/using-php/cases/q01-easy.md) result.4, [q03-complex](../../bench/using-php/cases/q03-complex.md) result.6 |
| R9 | using-php runs `composer audit --locked` as its own CI step and catches a PSR-4 case mismatch with `composer dump-autoload --optimize --strict-psr` before Linux does. | [Composer decides what runs in production](../../skills/stacks/using-php/SKILL.md#composer-decides-what-runs-in-production), [composer.md, Autoloading follows the file system](../../skills/stacks/using-php/references/composer.md#autoloading-follows-the-file-system) | Not yet measured |
| R10 | using-php bounds or resets `static` and global state in a queue worker or a persistent application server, so one job's state never reaches the next. | [Long-running PHP keeps state](../../skills/stacks/using-php/SKILL.md#long-running-php-keeps-state), [performance-and-memory.md, Long-running processes](../../skills/stacks/using-php/references/performance-and-memory.md#long-running-processes) | Not yet measured |
| R11 | using-php searches for an existing formula or rule by its inputs before writing one, and deletes everything its change left unused. | [Write code once, for a reader that exists](../../skills/stacks/using-php/SKILL.md#write-code-once-for-a-reader-that-exists) | Not yet measured |
| R12 | using-php loads for plain PHP, including a runtime upgrade that never names the language, and stays out of Laravel framework work. | [SKILL.md description](../../skills/stacks/using-php/SKILL.md) | [r01-direct](../../bench/using-php/cases/r01-direct.md), [r02-indirect](../../bench/using-php/cases/r02-indirect.md), [r03-near-miss](../../bench/using-php/cases/r03-near-miss.md) |
| R13 | using-php shapes code for its test: each rule a plain function or method that takes values and returns a result with no I/O or clock inside, I/O kept at a thin edge proven by one integration test, time and configuration passed in, and the rule tested with plain values and no mock of the project's own code. | [Shape code for its test](../../skills/stacks/using-php/SKILL.md#shape-code-for-its-test) | Not yet measured |

## Protected requirements

using-php protects six requirements: four security rules and two traps that lose data without an
error.

- **R2, strict comparisons.** [using-php's opening](../../skills/stacks/using-php/SKILL.md#use-php) gives the reason: PHP's defaults coerce quietly, so
  the first symptom is a wrong row or an open door, not an error.
- **R3, password storage.** [Security defaults](../../skills/stacks/using-php/SKILL.md#security-defaults) gives the reason: each row
  runs correctly until a client sends a hostile value.
- **R4, bound SQL values and allow-listed identifiers.** using-php's
  [security.md, SQL through PDO](../../skills/stacks/using-php/references/security.md#sql-through-pdo) gives the reason: binding an
  identifier sorts by a constant and raises nothing, so a test that checks for no exception passes.
- **R5, no `unserialize` or include path built from client data.**
  [Security defaults](../../skills/stacks/using-php/SKILL.md#security-defaults) and using-php's
  [security.md, Includes, paths and uploads](../../skills/stacks/using-php/references/security.md#includes-paths-and-uploads) give the reason:
  `unserialize` instantiates any class and runs its magic methods, and `include` executes PHP inside
  any file, whatever its extension.
- **R6, no reference left after `foreach`.** [Data traps that never throw](../../skills/stacks/using-php/SKILL.md#data-traps-that-never-throw)
  gives the reason: the last row is
  lost and the one before it appears twice.
- **R7, immutable dates clamped to the month.**
  [Data traps that never throw](../../skills/stacks/using-php/SKILL.md#data-traps-that-never-throw) gives the reason: `modify()`
  moves every variable holding the date, and 31 January plus one month becomes 3 March.

## Benchmark history

using-php's results are listed in [Benchmark history](../reports/benchmarks.md#using-php); the newest,
2026-10-24.json from 2026-10-24, ranked using-php better on 1 of 3 quality cases and the same on 2,
with routing 3/3, q03-complex at 0.906 with the skill against 0.875 without.[^result]

## Known gaps

using-php did not load on q01-easy in either skilled run of the Claude-only run comparing using-php
with no skill, 2026-10-24.json, so q01-easy result.1, result.2 and result.4 measured an agent without
the skill on both sides.[^result] In 2026-10-24.json, q02-medium was indistinguishable, every arm fixing the
month overflow, the shared `DateTime` and the wrong existing test, so R7 shows no gain.[^result] No arm
tested the cookie or include fixes, so R5's proof and R8 for those two fixes are untested, and skilled
q03-complex runs cost about twice the tokens.[^result] q01-easy result.3 and q02-medium result.4 grade
the fixture's own side effect and wrong test, which no using-php rule names.[^items] q03-complex result.1 grades only R2's loose `==` on
password hashes; no item grades the strict argument to `in_array` and `array_search` or `match`.
R1, R9, R10 and R11 are
not yet measured, and Codex and Grok were skipped by maintainer direction.[^result]

[^description]: [SKILL.md, description](../../skills/stacks/using-php/SKILL.md) loads using-php for PHP
    outside a framework's APIs, lists the work it covers, says it supplies PHP defaults, the failure
    each prevents and command-line proof, and declines Laravel framework behavior.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-php/SKILL.md#use-php) makes every comparison
    strict, every date immutable and every outside value checked where it enters, because PHP's
    defaults coerce quietly.
[^laravel]: [using-laravel's SKILL.md](../../skills/stacks/using-laravel/SKILL.md) loads for Laravel
    routing, Eloquent, queues, Blade and other backend behavior, and declines a non-Laravel PHP project.
[^ubuntu]: [using-ubuntu-server's SKILL.md](../../skills/stacks/using-ubuntu-server/SKILL.md) loads for
    work on an Ubuntu or Debian server from a shell, nginx and PHP-FPM included.
[^databases]: [using-mysql's SKILL.md](../../skills/stacks/using-mysql/SKILL.md) and
    [using-postgres' SKILL.md](../../skills/stacks/using-postgres/SKILL.md) load for each engine's
    schema, indexes, queries and operations.
[^testing]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) loads for
    designing, repairing and assessing automated tests and their feedback loop.
[^result]: [2026-10-24.json](../../bench/results/using-php/2026-10-24.json) records, under
    `agents.claude`, routing 3/3, `better` 1, `same` 2 and `worse` 0, q03-complex at 0.906 against 0.875 and q01-easy and
    q02-medium the same; under `quality.q01-easy.note`, the skill loading in neither skilled run; under
    `notes`, q02-medium indistinguishable, no arm testing the cookie or include fixes and skilled
    q03-complex runs at about twice the tokens; and under `agents.codex` and `agents.grok`, both skipped
    by maintainer direction.
[^near-miss]: [r03-near-miss](../../bench/using-php/cases/r03-near-miss.md) deploys using-php and
    using-laravel and expects using-php to stay unloaded for an authorization and eager-loading request.
[^items]: [q01-easy](../../bench/using-php/cases/q01-easy.md) result.3 grades the export rewriting the
    invoice's own lines, and [q02-medium](../../bench/using-php/cases/q02-medium.md) result.4 the
    existing test that asserts the defect; [SKILL.md](../../skills/stacks/using-php/SKILL.md) has no rule on either.
