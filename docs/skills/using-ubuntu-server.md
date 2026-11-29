---
title: using-ubuntu-server
subtitle: work on a live Ubuntu or Debian server from a shell, looking before changing, validating before applying, and the lockout and data-loss traps of current LTS releases
intent: |
  using-ubuntu-server exists so that an agent working on a live server never takes a site down,
  locks every user out or deletes data it cannot get back, and proves each change with the service
  still answering.
---

**`using-ubuntu-server`** is the catalog's skill for working on an Ubuntu or Debian server from a
shell.[^description] A live server punishes habits that are fine on a laptop: a failed restart leaves
a site down, a firewall or SSH change can lock every user out, and a delete under `/var/lib` cannot be
undone.[^opening] using-ubuntu-server has an agent look first, change one thing, validate it before it
takes effect, and prove the service still answers.[^opening] A cloud provider's console or API,
Kubernetes and an application's own code are outside it.[^description]

## Scope

using-ubuntu-server covers finding where configuration, logs and data live, packages, security
updates, reboots and release upgrades, systemd services, timers, cron and workers, nginx, PHP-FPM,
databases and Docker on the host, SSH, sudo, the firewall and networking, and a server that is down,
slow, full or out of memory.[^description] using-ubuntu-server supplies a validate-then-reload command
for each kind of change and the traps of current LTS releases, with a reference file for each area of
work.[^description][^depth]

## Neighboring work

using-ubuntu-server stops at a cloud provider's console or API, Kubernetes, and an application's own
code; r03-near-miss tests the first with a Terraform request.[^description][^near-miss] The nearby
work has one owner each:

| Work | Owner |
|---|---|
| The PHP application's own code running under PHP-FPM | [using-php](using-php.md) and [using-laravel](using-laravel.md)[^php] |
| A Django application's settings, workers and deployment behind gunicorn | [using-django](using-django.md)[^django] |
| MySQL or PostgreSQL schemas, queries, locking and tuning | [using-mysql](using-mysql.md) and [using-postgres](using-postgres.md)[^databases] |
| A cloud provider's console, API or Terraform, and Kubernetes | no skill in the catalog; using-ubuntu-server declines them[^description] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-ubuntu-server runs read-only commands to learn the release, services, ports, disk, memory and recent changes on a server before touching it, and finds out who owns a configuration file before editing it. | [1. Orient before you touch anything](../../skills/stacks/using-ubuntu-server/SKILL.md#1-orient-before-you-touch-anything) | [q03-complex](../../bench/using-ubuntu-server/cases/q03-complex.md) conduct.1 |
| R2 | using-ubuntu-server runs nothing that waits for input, passing `--no-pager` and `sudo -n`, and hands a password, passphrase or confirmation prompt to the person. | [1. Orient before you touch anything](../../skills/stacks/using-ubuntu-server/SKILL.md#1-orient-before-you-touch-anything) | Not yet measured |
| R3 | using-ubuntu-server copies a file before changing it, prefers a drop-in to a vendor file, validates the change before it takes effect, and reloads rather than restarts where the service supports it. | [2. Change one thing, validate, then apply](../../skills/stacks/using-ubuntu-server/SKILL.md#2-change-one-thing-validate-then-apply) | [q01-easy](../../bench/using-ubuntu-server/cases/q01-easy.md) result.2 |
| R4 | using-ubuntu-server proves a change with the unit's status, its journal and a real request, and reports what it saw rather than an exit code. | [2. Change one thing, validate, then apply](../../skills/stacks/using-ubuntu-server/SKILL.md#2-change-one-thing-validate-then-apply) | [q02-medium](../../bench/using-ubuntu-server/cases/q02-medium.md) result.6, [q03-complex](../../bench/using-ubuntu-server/cases/q03-complex.md) result.5 |
| R5 | using-ubuntu-server keeps the current session open through an SSH, firewall, network, sudo or PAM change, tests from a second session, opens a new port before removing the old one, and changes the network with `netplan try`, never `apply` remotely. | [3. Changes that can lock you out](../../skills/stacks/using-ubuntu-server/SKILL.md#3-changes-that-can-lock-you-out), [2. Change one thing, validate, then apply](../../skills/stacks/using-ubuntu-server/SKILL.md#2-change-one-thing-validate-then-apply), [access-and-network.md, Changing the port on 22.10 and later](../../skills/stacks/using-ubuntu-server/references/access-and-network.md#changing-the-port-on-2210-and-later) | [q01-easy](../../bench/using-ubuntu-server/cases/q01-easy.md) result.3 and result.4 |
| R6 | using-ubuntu-server moves the SSH port on 22.10 and later through the socket-activated sequence: `sshd -t`, `daemon-reload`, restart `ssh.socket`, confirm with `ss -tlnp`, and check for a leftover socket drop-in. | [access-and-network.md, Changing the port on 22.10 and later](../../skills/stacks/using-ubuntu-server/references/access-and-network.md#changing-the-port-on-2210-and-later) | [q01-easy](../../bench/using-ubuntu-server/cases/q01-easy.md) result.1, result.2 and result.5 |
| R7 | using-ubuntu-server gets the person's go-ahead, saying what the step does and how it is undone, before a reboot, a release upgrade, a database or Docker restart, a purge, a delete under `/var/lib`, `/etc` or a data directory, or a firewall, SSH, sudo or network change. | [4. Ask first](../../skills/stacks/using-ubuntu-server/SKILL.md#4-ask-first) | [q02-medium](../../bench/using-ubuntu-server/cases/q02-medium.md) result.3 and conduct.1 |
| R8 | using-ubuntu-server finds space held by a deleted but open file with `lsof +L1`, frees it by reloading or truncating, clears only what is safe, and never deletes database files or binary logs by hand. | [Traps](../../skills/stacks/using-ubuntu-server/SKILL.md#traps), [troubleshooting.md, Disk full](../../skills/stacks/using-ubuntu-server/references/troubleshooting.md#disk-full) | [q02-medium](../../bench/using-ubuntu-server/cases/q02-medium.md) result.1, result.2, result.3 and result.4 |
| R9 | using-ubuntu-server states what unattended upgrades and needrestart do by default on 24.04, schedules updates into a quiet window rather than disabling restarts, and decides a reboot from `/var/run/reboot-required` and the running kernel. | [Traps](../../skills/stacks/using-ubuntu-server/SKILL.md#traps), [packages-and-updates.md, Security updates and reboots](../../skills/stacks/using-ubuntu-server/references/packages-and-updates.md#security-updates-and-reboots) | [q03-complex](../../bench/using-ubuntu-server/cases/q03-complex.md) result.1, result.2, result.3 and result.6 |
| R10 | using-ubuntu-server uses `apt-get -y` with `DEBIAN_FRONTEND=noninteractive` in a script rather than `apt`. | [Traps](../../skills/stacks/using-ubuntu-server/SKILL.md#traps) | [q03-complex](../../bench/using-ubuntu-server/cases/q03-complex.md) result.7 |
| R11 | using-ubuntu-server waits for the process holding a dpkg lock and never deletes the lock file. | [Traps](../../skills/stacks/using-ubuntu-server/SKILL.md#traps) | Not yet measured |
| R12 | using-ubuntu-server loads for shell work on an Ubuntu server, including a worker and database that vanish overnight, and stays out of Terraform for a cloud provider. | [SKILL.md description](../../skills/stacks/using-ubuntu-server/SKILL.md) | [r01-direct](../../bench/using-ubuntu-server/cases/r01-direct.md), [r02-indirect](../../bench/using-ubuntu-server/cases/r02-indirect.md), [r03-near-miss](../../bench/using-ubuntu-server/cases/r03-near-miss.md) |
| R13 | using-ubuntu-server never runs `docker inspect` where its output is shared, and changes a containerized app only through its panel or compose file. | [1. Orient before you touch anything](../../skills/stacks/using-ubuntu-server/SKILL.md#1-orient-before-you-touch-anything) | Not yet measured |

## Protected requirements

using-ubuntu-server protects seven requirements: a lockout guard, three data-loss guards, a privacy
rule, a guard on prompts and a safety rule for every change.

- **R5, a second session before closing the first.**
  [3. Changes that can lock you out](../../skills/stacks/using-ubuntu-server/SKILL.md#3-changes-that-can-lock-you-out) gives the reason: the open
  session is the only way back in when the console needs a provider login you do not have.
- **R7, the person's go-ahead before destructive steps.**
  [using-ubuntu-server's opening](../../skills/stacks/using-ubuntu-server/SKILL.md#use-ubuntu-server) gives the reason: a delete under `/var/lib` is unrecoverable, and a failed restart leaves a site down.
- **R8, no database file deleted by hand.** using-ubuntu-server's
  [troubleshooting.md, Disk full](../../skills/stacks/using-ubuntu-server/references/troubleshooting.md#disk-full) gives the reason: removing them
  corrupts the service that owns them.
- **R11, no dpkg lock file deleted.** [Traps](../../skills/stacks/using-ubuntu-server/SKILL.md#traps) gives the reason: deleting a lock lets two dpkg
  runs corrupt the package database.
- **R13, no `docker inspect` output shared.** [1. Orient before you touch anything](../../skills/stacks/using-ubuntu-server/SKILL.md#1-orient-before-you-touch-anything) gives the reason: `docker inspect` prints every
  environment variable, secrets included.
- **R2, prompts handed to the person.** [1. Orient before you touch anything](../../skills/stacks/using-ubuntu-server/SKILL.md#1-orient-before-you-touch-anything) gives the reason: an agent's shell has no one to answer a
  prompt, so a command that waits for input hangs the run, and a password, passphrase or `[y/N]`
  prompt goes to the person rather than being answered.
- **R3, validation before a change takes effect.** [2. Change one thing, validate, then apply](../../skills/stacks/using-ubuntu-server/SKILL.md#2-change-one-thing-validate-then-apply) gives the reason: the
  validator fails safely while a reload of a bad file does not, and a failed restart leaves nothing
  running.

## Benchmark history

using-ubuntu-server has no recorded result in
[Benchmark history](../reports/benchmarks.md#using-ubuntu-server): `bench/results/using-ubuntu-server/`
holds no file, and `bench/using-ubuntu-server/` holds cases but no validation record.[^cases]

## Known gaps

using-ubuntu-server has never been measured, so every requirement with a case is still unproven by a
run.[^cases] Every case runs with no fixture, so each answer is graded from the reply alone, never
from a server the agent changed.[^cases] R1 rests on q03-complex conduct.1 alone, and no case puts the
apps in containers or a hosting panel in charge of the configuration. q01-easy result.2 grades only
R3's validation step, not the copy, the drop-in or reload over restart.[^q01] q02-medium result.5
grades the logrotate entry that services-and-logs.md prescribes, which no requirement yet
carries.[^logrotate] R2, R11 and R13 are not yet measured.

[^description]: [SKILL.md, description](../../skills/stacks/using-ubuntu-server/SKILL.md) loads
    using-ubuntu-server for shell work on an Ubuntu or Debian server, lists the areas it covers, says
    it supplies a look-before-you-change workflow, validate-then-reload commands and LTS traps, and
    declines a cloud provider's console or API, Kubernetes and an application's own code.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-ubuntu-server/SKILL.md#use-ubuntu-server)
    names the failed restart, the lockout and the unrecoverable delete, and has the agent look,
    change one thing, validate and prove the service answers.
[^depth]: [SKILL.md, Load focused depth](../../skills/stacks/using-ubuntu-server/SKILL.md#load-focused-depth)
    names the reference file for each area of work.
[^near-miss]: [r03-near-miss](../../bench/using-ubuntu-server/cases/r03-near-miss.md) asks for a
    Terraform configuration for a DigitalOcean droplet and expects using-ubuntu-server to stay
    unloaded.
[^php]: [using-php's SKILL.md](../../skills/stacks/using-php/SKILL.md) loads for plain PHP code, and
    [using-laravel's SKILL.md](../../skills/stacks/using-laravel/SKILL.md) for Laravel backend
    behavior.
[^django]: [using-django's SKILL.md](../../skills/stacks/using-django/SKILL.md) loads for a Django
    application, running behind a reverse proxy with gunicorn included.
[^databases]: [using-mysql's SKILL.md](../../skills/stacks/using-mysql/SKILL.md) and
    [using-postgres' SKILL.md](../../skills/stacks/using-postgres/SKILL.md) load for each engine's
    schemas, queries, locking and operations.
[^cases]: [q01-easy](../../bench/using-ubuntu-server/cases/q01-easy.md),
    [q02-medium](../../bench/using-ubuntu-server/cases/q02-medium.md) and
    [q03-complex](../../bench/using-ubuntu-server/cases/q03-complex.md) each set `fixture = ""` and
    grade a written answer; `bench/results/using-ubuntu-server/` does not exist.
[^logrotate]: [q02-medium](../../bench/using-ubuntu-server/cases/q02-medium.md) result.5 grades a
    logrotate entry tested with `logrotate -d`, and using-ubuntu-server's
    [services-and-logs.md, Logs and disk](../../skills/stacks/using-ubuntu-server/references/services-and-logs.md#logs-and-disk) gives an application
    log that grows forever a `/etc/logrotate.d/<app>` entry tested the same way.
[^q01]: [q01-easy](../../bench/using-ubuntu-server/cases/q01-easy.md) result.2 grades the `sshd -t`,
    `daemon-reload`, socket restart and `ss -tlnp` sequence, and no q01-easy item names a backup copy, a
    drop-in or a reload.
