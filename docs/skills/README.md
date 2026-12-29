---
title: Skills
subtitle: one page for each skill in the catalog, with what each page covers
---

A **skill** in the catalog is a folder under `skills/<group>/` whose `SKILL.md` an agent loads when the
skill's description matches the work.[^skill][^trigger] Each page here is named after one skill and records the
job that skill must keep doing.[^docs-block]

| Page | Covers |
|---|---|
| [debugging-code](debugging-code.md) | failures whose cause is not yet proved, the evidence kept before any theory, one hypothesis at a time, and the stack mechanics for eight stacks[^debugging-code] |
| [designing-admin-screens](designing-admin-screens.md) | the screens staff work in, from one app frame and patterns decided once to measured sizes, example screens and the check of the look[^designing-admin-screens] |
| [designing-apis](designing-apis.md) | HTTP and REST interface design, from resources, methods and status codes to pagination, idempotency, authorization, versioning and the tested contract[^designing-apis] |
| [designing-assets](designing-assets.md) | logos, icon families, SVGs, illustrations, backgrounds, textures and patterns, from the asset contract and visual grammar to prompting, construction, export and rights[^designing-assets] |
| [designing-databases](designing-databases.md) | engine-neutral relational modeling, from normalization, keys and constraints to history, deletion, sensitive data and proving a shape at volume[^designing-databases] |
| [designing-landing-pages](designing-landing-pages.md) | campaign landing pages and focused conversion paths, from the conversion contract and metric ledger to the message map, page and flow, measurement, experiments and rendered proof[^designing-landing-pages] |
| [designing-pdfs](designing-pdfs.md) | new designed PDFs built locally with ReportLab, with the pagination rules for tables, images and glyphs and the render-every-page check[^designing-pdfs] |
| [designing-ui-ux](designing-ui-ux.md) | web interface design and critique, from task flow, states and actions to hierarchy, feedback, accessibility, responsive behavior and rendered verification[^designing-ui-ux] |
| [directing-ai-video](directing-ai-video.md) | AI-generated footage of a recurring person, from the motion brief and keyframes to continuous clip chains, reels with natural cuts, mid-clip judging, the take log and installed sequences[^directing-ai-video] |
| [directing-character-images](directing-character-images.md) | AI images of a recurring character, from the identity lock and edit-first workflow to one change per edit, whole-body inspection, diagnosing failed takes, the record and rights[^directing-character-images] |
| [engineering-performance](engineering-performance.md) | slowness, regressions, benchmarks and load tests, the performance contract written before measuring, and the proof an optimization needs[^engineering-performance] |
| [game-2d-art](game-2d-art.md) | production 2D game art held to a runtime contract of scale, base points, stable IDs, metadata and validation in the shipped path[^game-2d-art] |
| [game-2d-rendering](game-2d-rendering.md) | an engine-agnostic 2D renderer as a read-only projection of game state, with semantic order, bounded work, explicit sampling and layered visual proof[^game-2d-rendering] |
| [game-3d-models](game-3d-models.md) | 3D models built from the whole toward their parts, the tests that decide a part, kit contracts, and review against references at the target camera[^game-3d-models] |
| [game-agent-behavior](game-agent-behavior.md) | how game and simulation agents decide, with the think/act split, claims released on every exit, staggered decision budgets, decision traces and proof fixtures[^game-agent-behavior] |
| [game-animation](game-animation.md) | engine-agnostic runtime animation as a presentation of committed game meaning, with clip and transition contracts, one movement authority, safe events and a transition proof matrix[^game-animation] |
| [game-cameras-and-controls](game-cameras-and-controls.md) | a game's camera and controls as one perception-action contract, from player tasks through layered camera behavior, semantic actions, rebinding and motion comfort[^game-cameras-and-controls] |
| [game-design](game-design.md) | a game's experience contract traced into mechanics, nested player loops, legible choices, challenge and fairness, economies, and player agency[^game-design] |
| [game-isometric-worlds](game-isometric-worlds.md) | one coordinate-and-visibility contract for a 2D isometric or dimetric world, covering projection and its inverse, surface picking, footpoints, occlusion order, culling and quarter-turn rotation[^game-isometric-worlds] |
| [game-levels](game-levels.md) | game levels derived from measured movement, camera and challenge metrics, with beat maps, graybox blockouts, encounter state machines and validation before and after art[^game-levels] |
| [game-management-sims](game-management-sims.md) | city-builders, colony sims, factory and tycoon games designed around a management promise, simulation detail budgeted by player value, binding constraints, indirect control, crises and inspectable causes[^game-management-sims] |
| [game-pathfinding](game-pathfinding.md) | search-space choice, exact bounded A* checked against an oracle, reachability checks, request queues, local edit repair and deterministic path delivery[^game-pathfinding] |
| [game-player-experience](game-player-experience.md) | the information contract, onboarding, proportional feedback, the HUD and menus, difficulty and assists, error recovery, and accessibility testing with affected players[^game-player-experience] |
| [game-runtimes](game-runtimes.md) | the runtime contract, fixed-step simulation with interpolation, bounded catch-up, pause clocks, tick commands, structural commits, stable handles, events, replay envelopes and save boundaries[^game-runtimes] |
| [game-tile-worlds](game-tile-worlds.md) | the grid contract, storage chosen by world shape, height models, autotile resolution, footprints and occupancy, one plan shared by preview and commit, and dirty propagation checked against a full rebuild[^game-tile-worlds] |
| [game-traffic](game-traffic.md) | lane graphs, car-following, early lane choice, junction entry, gridlock exits, congestion routing and the order to buy scale for road vehicles[^game-traffic] |
| [game-unreal-ui](game-unreal-ui.md) | the interface contract, the smallest Unreal UI stack, the C++ and Widget Blueprint seam, event-driven updates, reversible input transitions, localizable and accessible presentation, and layered UI proof[^game-unreal-ui] |
| [game-unreal-worlds](game-unreal-worlds.md) | the Unreal generation contract, the one-way pipeline from semantic records to assets, facilities chosen from proved needs, determinism traps, headless commandlet runs and manifest-based proof[^game-unreal-worlds] |
| [game-world-generation](game-world-generation.md) | the generation contract, semantic world records, the reproduction envelope, staged passes, hard and soft constraints, bounded repair, designer overrides, seed suites and input provenance[^game-world-generation] |
| [game-world-simulations](game-world-simulations.md) | the simulation contract, one authoritative home per fact, fidelity chosen from consequences, phase and cadence contracts, keyed randomness, local invalidation checked against a full oracle, snapshots and causal traces[^game-world-simulations] |
| [managing-development-work](managing-development-work.md) | taking on, sizing, slicing, delegating, resuming and finishing a software change, with the work contract and the proof that closes it[^managing-development-work] |
| [managing-github](managing-github.md) | GitHub issues, pull requests, reviews, merges, releases and branch cleanup, the authorization each mutation needs, and the readback that proves it stored[^managing-github] |
| [marketing-ecommerce](marketing-ecommerce.md) | a multi-product shop's discovery, product truth, cart and checkout state, promotions, abandonment recovery and measurement against retained contribution[^marketing-ecommerce] |
| [marketing-lead-compliance](marketing-lead-compliance.md) | U.S. compliance gates for marketing leads, calls and texts, resolved into fail-closed, reconstructable allow, deny or legal-review decisions[^marketing-lead-compliance] |
| [marketing-search-visibility](marketing-search-visibility.md) | technical SEO, on-page content, structured data and AI-answer citation, checked against what each URL returns, with the evidence class of every finding[^marketing-search-visibility] |
| [naming-software-terms](naming-software-terms.md) | names for fields, tables, endpoints, events, functions, settings and statuses, interface text, one term per concept across layers, and renames that keep consumers working[^naming-software-terms] |
| [researching-competitors](researching-competitors.md) | a rival's business, pricing, positioning and capability from public records, and the evidence tier each claim carries[^researching-competitors] |
| [researching-customers](researching-customers.md) | who customers are and what they need, the bias in published customer evidence, and survey, interview and sample design[^researching-customers] |
| [researching-markets](researching-markets.md) | market size and demand built bottom-up from counted public data, reported as a range with its assumptions, and the provenance traps in published figures[^researching-markets] |
| [researching-topics](researching-topics.md) | research, fact-checks and cited briefings built from opened primary sources, with claim-level citations and a final evidence audit[^researching-topics] |
| [reviewing-code](reviewing-code.md) | reviews of a diff, branch, pull request or finished implementation, findings proved from trigger to impact, depth passes the change earns, and one readiness verdict[^reviewing-code] |
| [testing-code](testing-code.md) | designing, repairing, assessing and speeding up automated tests, the boundary that contains the risk, proof that a test can fail, and run evidence read in full[^testing-code] |
| [using-axmol](using-axmol.md) | Axmol games against a pinned engine version, engine-object ownership, coordinates, shaders and builds, and the proof each change needs[^using-axmol] |
| [using-blender](using-blender.md) | Blender geometry built and exported from a script, the headless determinism contract, modifier orders, UVs and normals, and the assertions before an export[^using-blender] |
| [using-cpp](using-cpp.md) | C++ ownership and lifetime, undefined behavior, headers and CMake targets, sanitizers, stale build artifacts, and the evidence behind each finding[^using-cpp] |
| [using-csharp](using-csharp.md) | C# targets and runtimes, replayable simulation state, money and rounding, culture-safe saves, allocation per tick, and code written once[^using-csharp] |
| [using-django](using-django.md) | Django and DRF applications, the check gate, access and query counts, transactions and tasks, migrations, and the deploy traps tests do not reach[^using-django] |
| [using-electron](using-electron.md) | Electron's preload bridge and IPC handlers, navigation guards, custom protocols, fuses, packaging and signing, and the run that proves each change[^using-electron] |
| [using-gdscript](using-gdscript.md) | statically typed Godot 4 GDScript, the traps that log an error and exit 0, packed-array simulations, replayable saves, and the headless checks that prove a change[^using-gdscript] |
| [using-godot](using-godot.md) | Godot 4 engine behavior against the pinned version, node lifetime, the import cache and file moves, the C# boundary, simulation scale, and runs that prove a change[^using-godot] |
| [using-inertia](using-inertia.md) | the Inertia.js page protocol, public prop shapes, server authorization, visits and redirects, prop evaluation, history, SSR, and v2 to v3 upgrades[^using-inertia] |
| [using-javascript](using-javascript.md) | JavaScript and TypeScript outside a component framework, values that are wrong without an error, async failures, untrusted input, dependency safety, and command-line proof[^using-javascript] |
| [using-laravel](using-laravel.md) | Laravel backend behavior in the codebase's own patterns, authorization and validated input, Eloquent queries, queues and outbound HTTP, migrations, deploys, and code written once[^using-laravel] |
| [using-mongodb](using-mongodb.md) | MongoDB document design, ESR indexes and query plans, write and read concern, transactions, filters that go empty or come from requests, and safe work on a live database[^using-mongodb] |
| [using-mysql](using-mysql.md) | MySQL and InnoDB schemas, keys and indexes, execution plans, locking and deadlocks, online DDL, replication lag and connections, and the server evidence each change needs[^using-mysql] |
| [using-php](using-php.md) | plain PHP outside a framework's APIs, its strict comparisons, security defaults, silent data traps and command-line proof[^using-php] |
| [using-postgres](using-postgres.md) | PostgreSQL schemas, indexes, row-level security, privileges, pooling, locking and the plans that prove a change[^using-postgres] |
| [using-python](using-python.md) | Python code within the repository's declared runtime and conventions, its error and resource boundaries, security traps and measured performance[^using-python] |
| [using-reactjs](using-reactjs.md) | React 19 components and hooks, derived state, effects and their cleanups, external stores, hydration, security and measured rendering work[^using-reactjs] |
| [using-redis](using-redis.md) | Redis and Valkey as a cache, queue, lock or counter, key and type choice, TTLs and eviction, commands that block the server, and safe work on a live instance[^using-redis] |
| [using-rust](using-rust.md) | Rust code against the project's toolchain and floor, its error, async and unsafe defaults, the checks that cover it, and measured performance[^using-rust] |
| [using-sqlite](using-sqlite.md) | SQLite as a file-backed, dynamically typed, single-writer engine, its connection settings, live backups, migrations and query plans[^using-sqlite] |
| [using-tailwindcss](using-tailwindcss.md) | CSS and Tailwind CSS v4 styling, class detection, conflicts, focus and dark mode, stacking, and the emitted CSS that proves a style rendered[^using-tailwindcss] |
| [using-tauri](using-tauri.md) | Tauri 2 apps, commands across the bridge, capabilities, permissions and scopes, CSP, signing and the updater, and the invoke that proves a change[^using-tauri] |
| [using-ubuntu-server](using-ubuntu-server.md) | work on a live Ubuntu or Debian server from a shell, looking before changing, validating before applying, and the lockout and data-loss traps of current LTS releases[^using-ubuntu-server] |
| [using-unreal-engine](using-unreal-engine.md) | Unreal Engine C++ and tooling, the layer and engine owner each piece of work belongs to, lifetimes, assets and saves, network authority, and build and Automation proof[^using-unreal-engine] |
| [using-vuejs](using-vuejs.md) | Vue 3 and Nuxt components, reactive connections, watchers and their cleanup, request-local SSR state, Nuxt fetching and behavior-level tests[^using-vuejs] |
| [writing-advertising-copy](writing-advertising-copy.md) | paid search, social, Pin and display ad copy, its message spine and voice, keyword and destination match, and the claims it must not make[^writing-advertising-copy] |
| [writing-agent-instructions](writing-agent-instructions.md) | a repository's AGENTS.md and its CLAUDE.md copy, the house section order, the smallest-complete-change rule, and the checks that prove the file works[^writing-agent-instructions] |
| [writing-blog-posts](writing-blog-posts.md) | the owner's notes or draft edited into a blog post or devlog, the source ledger behind every claim, the owner's voice, and the editor's report[^writing-blog-posts] |
| [writing-bug-tickets](writing-bug-tickets.md) | bug tickets and defect reports, their reproduction, tested scope and pass-or-fail fix condition, and what stays a suspicion or a gap[^writing-bug-tickets] |
| [writing-docs](writing-docs.md) | a project's docs folder written from the code with every statement cited, organized the way a person meets the product, and checked in Rundesk or by hand[^writing-docs] |
| [writing-implementation-plans](writing-implementation-plans.md) | executable implementation plans grounded in the repository, the least work for each requirement, ordered tasks with observable proof, and the authority a plan never grants[^writing-implementation-plans] |
| [writing-prose](writing-prose.md) | the English layer for any text a person reads, the three C's every piece must pass, and the tells of machine-written prose it keeps out[^prose] |
| [writing-release-notes](writing-release-notes.md) | customer release notes built from the net change, and the work the notes leave out[^release-notes] |
| [writing-skills](writing-skills.md) | creating, editing, splitting and testing a skill, its description as the whole trigger, its body and references, and the comparison that proves it earns its context[^writing-skills] |
| [writing-social-content](writing-social-content.md) | organic posts, captions, carousel, Reel, Story and Pin copy, the evidence and voice behind them, adaptation per platform, accessibility, and the account actions the skill never takes[^writing-social-content] |
| [writing-stories](writing-stories.md) | editing a writer's own stories at the level asked, judged against the whole story, with nothing authored, story files and Rundesk's Pages changed the writing app's own way, and structural feedback only on request[^writing-stories] |
| [writing-task-tickets](writing-task-tickets.md) | task tickets and user stories written from the user's side, epics as roadmap milestones, outcome-level pass-or-fail requirements, technical notes for engineering, and what a ticket leaves out[^writing-task-tickets] |

[^skill]: [AGENTS.md, Project Layout](../../AGENTS.md#project-layout) defines a skill as a
    directory under `skills/<group>/` holding a `SKILL.md`, and [CONVENTIONS.md, Naming, groups and
    frontmatter](../../CONVENTIONS.md#naming-groups-and-frontmatter) says its frontmatter holds only a
    `name` and a `description`.
[^trigger]: [benchmark-skill.md, Before starting](../../prompts/benchmark-skill.md#before-starting)
    calls a skill's description its whole trigger: a skill whose description does not match never loads.
[^docs-block]: [`scripts/check.sh`](../../scripts/check.sh), the docs block opening "docs/ says why",
    fails a page in `docs/skills/` other than `README.md` named after no skill in the catalog.
[^prose]: [writing-prose's SKILL.md](../../skills/writing/writing-prose/SKILL.md) loads whenever an
    agent writes text a person will read, alongside the skill that owns the form, and requires
    coherence, cadence and cohesion.
[^release-notes]: [writing-release-notes' SKILL.md](../../skills/writing/writing-release-notes/SKILL.md)
    builds customer release notes from the change between two releases.
[^debugging-code]: [debugging-code's SKILL.md](../../skills/development/debugging-code/SKILL.md) holds the description that routes
    the work to debugging-code and the rules the page records.
[^designing-admin-screens]: [designing-admin-screens' SKILL.md](../../skills/design/designing-admin-screens/SKILL.md) holds the description that routes
    the work to designing-admin-screens and the rules the page records.
[^designing-apis]: [designing-apis' SKILL.md](../../skills/design/designing-apis/SKILL.md) holds the description that routes
    the work to designing-apis and the rules the page records.
[^designing-assets]: [designing-assets' SKILL.md](../../skills/design/designing-assets/SKILL.md) holds the description that routes
    the work to designing-assets and the rules the page records.
[^designing-databases]: [designing-databases' SKILL.md](../../skills/design/designing-databases/SKILL.md) holds the description that routes
    the work to designing-databases and the rules the page records.
[^designing-landing-pages]: [designing-landing-pages' SKILL.md](../../skills/design/designing-landing-pages/SKILL.md) holds the description that routes
    the work to designing-landing-pages and the rules the page records.
[^designing-pdfs]: [designing-pdfs' SKILL.md](../../skills/design/designing-pdfs/SKILL.md) holds the description that routes
    the work to designing-pdfs and the rules the page records.
[^designing-ui-ux]: [designing-ui-ux's SKILL.md](../../skills/design/designing-ui-ux/SKILL.md) holds the description that routes
    the work to designing-ui-ux and the rules the page records.
[^directing-ai-video]: [directing-ai-video's SKILL.md](../../skills/media/directing-ai-video/SKILL.md) holds the description that routes
    the work to directing-ai-video and the rules the page records.
[^directing-character-images]: [directing-character-images' SKILL.md](../../skills/media/directing-character-images/SKILL.md) holds the description that routes
    the work to directing-character-images and the rules the page records.
[^engineering-performance]: [engineering-performance's SKILL.md](../../skills/development/engineering-performance/SKILL.md) holds the description that routes
    the work to engineering-performance and the rules the page records.
[^game-2d-art]: [game-2d-art's SKILL.md](../../skills/games/game-2d-art/SKILL.md) holds the description that routes
    the work to game-2d-art and the rules the page records.
[^game-2d-rendering]: [game-2d-rendering's SKILL.md](../../skills/games/game-2d-rendering/SKILL.md) holds the description that routes
    the work to game-2d-rendering and the rules the page records.
[^game-3d-models]: [game-3d-models' SKILL.md](../../skills/games/game-3d-models/SKILL.md) holds the description that routes
    the work to game-3d-models and the rules the page records.
[^game-agent-behavior]: [game-agent-behavior's SKILL.md](../../skills/games/game-agent-behavior/SKILL.md) holds the description that routes
    the work to game-agent-behavior and the rules the page records.
[^game-animation]: [game-animation's SKILL.md](../../skills/games/game-animation/SKILL.md) holds the description that routes
    the work to game-animation and the rules the page records.
[^game-cameras-and-controls]: [game-cameras-and-controls' SKILL.md](../../skills/games/game-cameras-and-controls/SKILL.md) holds the description that routes
    the work to game-cameras-and-controls and the rules the page records.
[^game-design]: [game-design's SKILL.md](../../skills/games/game-design/SKILL.md) holds the description that routes
    the work to game-design and the rules the page records.
[^game-isometric-worlds]: [game-isometric-worlds' SKILL.md](../../skills/games/game-isometric-worlds/SKILL.md) holds the description that routes
    the work to game-isometric-worlds and the rules the page records.
[^game-levels]: [game-levels' SKILL.md](../../skills/games/game-levels/SKILL.md) holds the description that routes
    the work to game-levels and the rules the page records.
[^game-management-sims]: [game-management-sims' SKILL.md](../../skills/games/game-management-sims/SKILL.md) holds the description that routes
    the work to game-management-sims and the rules the page records.
[^game-pathfinding]: [game-pathfinding's SKILL.md](../../skills/games/game-pathfinding/SKILL.md) holds the description that routes
    the work to game-pathfinding and the rules the page records.
[^game-player-experience]: [game-player-experience's SKILL.md](../../skills/games/game-player-experience/SKILL.md) holds the description that routes
    the work to game-player-experience and the rules the page records.
[^game-runtimes]: [game-runtimes' SKILL.md](../../skills/games/game-runtimes/SKILL.md) holds the description that routes
    the work to game-runtimes and the rules the page records.
[^game-tile-worlds]: [game-tile-worlds' SKILL.md](../../skills/games/game-tile-worlds/SKILL.md) holds the description that routes
    the work to game-tile-worlds and the rules the page records.
[^game-traffic]: [game-traffic's SKILL.md](../../skills/games/game-traffic/SKILL.md) holds the description that routes
    the work to game-traffic and the rules the page records.
[^game-unreal-ui]: [game-unreal-ui's SKILL.md](../../skills/games/game-unreal-ui/SKILL.md) holds the description that routes
    the work to game-unreal-ui and the rules the page records.
[^game-unreal-worlds]: [game-unreal-worlds' SKILL.md](../../skills/games/game-unreal-worlds/SKILL.md) holds the description that routes
    the work to game-unreal-worlds and the rules the page records.
[^game-world-generation]: [game-world-generation's SKILL.md](../../skills/games/game-world-generation/SKILL.md) holds the description that routes
    the work to game-world-generation and the rules the page records.
[^game-world-simulations]: [game-world-simulations' SKILL.md](../../skills/games/game-world-simulations/SKILL.md) holds the description that routes
    the work to game-world-simulations and the rules the page records.
[^managing-development-work]: [managing-development-work's SKILL.md](../../skills/development/managing-development-work/SKILL.md) holds the description that routes
    the work to managing-development-work and the rules the page records.
[^managing-github]: [managing-github's SKILL.md](../../skills/development/managing-github/SKILL.md) holds the description that routes
    the work to managing-github and the rules the page records.
[^marketing-ecommerce]: [marketing-ecommerce's SKILL.md](../../skills/marketing/marketing-ecommerce/SKILL.md) holds the description that routes
    the work to marketing-ecommerce and the rules the page records.
[^marketing-lead-compliance]: [marketing-lead-compliance's SKILL.md](../../skills/marketing/marketing-lead-compliance/SKILL.md) holds the description that routes
    the work to marketing-lead-compliance and the rules the page records.
[^marketing-search-visibility]: [marketing-search-visibility's SKILL.md](../../skills/marketing/marketing-search-visibility/SKILL.md) holds the description that routes
    the work to marketing-search-visibility and the rules the page records.
[^naming-software-terms]: [naming-software-terms' SKILL.md](../../skills/development/naming-software-terms/SKILL.md) holds the description that routes
    the work to naming-software-terms and the rules the page records.
[^researching-competitors]: [researching-competitors' SKILL.md](../../skills/research/researching-competitors/SKILL.md) holds the description that routes
    the work to researching-competitors and the rules the page records.
[^researching-customers]: [researching-customers' SKILL.md](../../skills/research/researching-customers/SKILL.md) holds the description that routes
    the work to researching-customers and the rules the page records.
[^researching-markets]: [researching-markets' SKILL.md](../../skills/research/researching-markets/SKILL.md) holds the description that routes
    the work to researching-markets and the rules the page records.
[^researching-topics]: [researching-topics' SKILL.md](../../skills/research/researching-topics/SKILL.md) holds the description that routes
    the work to researching-topics and the rules the page records.
[^reviewing-code]: [reviewing-code's SKILL.md](../../skills/development/reviewing-code/SKILL.md) holds the description that routes
    the work to reviewing-code and the rules the page records.
[^testing-code]: [testing-code's SKILL.md](../../skills/development/testing-code/SKILL.md) holds the description that routes
    the work to testing-code and the rules the page records.
[^using-axmol]: [using-axmol's SKILL.md](../../skills/stacks/using-axmol/SKILL.md) holds the description that routes
    the work to using-axmol and the rules the page records.
[^using-blender]: [using-blender's SKILL.md](../../skills/stacks/using-blender/SKILL.md) holds the description that routes
    the work to using-blender and the rules the page records.
[^using-cpp]: [using-cpp's SKILL.md](../../skills/stacks/using-cpp/SKILL.md) holds the description that routes
    the work to using-cpp and the rules the page records.
[^using-csharp]: [using-csharp's SKILL.md](../../skills/stacks/using-csharp/SKILL.md) holds the description that routes
    the work to using-csharp and the rules the page records.
[^using-django]: [using-django's SKILL.md](../../skills/stacks/using-django/SKILL.md) holds the description that routes
    the work to using-django and the rules the page records.
[^using-electron]: [using-electron's SKILL.md](../../skills/stacks/using-electron/SKILL.md) holds the description that routes
    the work to using-electron and the rules the page records.
[^using-gdscript]: [using-gdscript's SKILL.md](../../skills/stacks/using-gdscript/SKILL.md) holds the description that routes
    the work to using-gdscript and the rules the page records.
[^using-godot]: [using-godot's SKILL.md](../../skills/stacks/using-godot/SKILL.md) holds the description that routes
    the work to using-godot and the rules the page records.
[^using-inertia]: [using-inertia's SKILL.md](../../skills/stacks/using-inertia/SKILL.md) holds the description that routes
    the work to using-inertia and the rules the page records.
[^using-javascript]: [using-javascript's SKILL.md](../../skills/stacks/using-javascript/SKILL.md) holds the description that routes
    the work to using-javascript and the rules the page records.
[^using-laravel]: [using-laravel's SKILL.md](../../skills/stacks/using-laravel/SKILL.md) holds the description that routes
    the work to using-laravel and the rules the page records.
[^using-mongodb]: [using-mongodb's SKILL.md](../../skills/stacks/using-mongodb/SKILL.md) holds the description that routes
    the work to using-mongodb and the rules the page records.
[^using-mysql]: [using-mysql's SKILL.md](../../skills/stacks/using-mysql/SKILL.md) holds the description that routes
    the work to using-mysql and the rules the page records.
[^using-php]: [using-php's SKILL.md](../../skills/stacks/using-php/SKILL.md) holds the description that routes
    the work to using-php and the rules the page records.
[^using-postgres]: [using-postgres' SKILL.md](../../skills/stacks/using-postgres/SKILL.md) holds the description that routes
    the work to using-postgres and the rules the page records.
[^using-python]: [using-python's SKILL.md](../../skills/stacks/using-python/SKILL.md) holds the description that routes
    the work to using-python and the rules the page records.
[^using-reactjs]: [using-reactjs' SKILL.md](../../skills/stacks/using-reactjs/SKILL.md) holds the description that routes
    the work to using-reactjs and the rules the page records.
[^using-redis]: [using-redis' SKILL.md](../../skills/stacks/using-redis/SKILL.md) holds the description that routes
    the work to using-redis and the rules the page records.
[^using-rust]: [using-rust's SKILL.md](../../skills/stacks/using-rust/SKILL.md) holds the description that routes
    the work to using-rust and the rules the page records.
[^using-sqlite]: [using-sqlite's SKILL.md](../../skills/stacks/using-sqlite/SKILL.md) holds the description that routes
    the work to using-sqlite and the rules the page records.
[^using-tailwindcss]: [using-tailwindcss' SKILL.md](../../skills/stacks/using-tailwindcss/SKILL.md) holds the description that routes
    the work to using-tailwindcss and the rules the page records.
[^using-tauri]: [using-tauri's SKILL.md](../../skills/stacks/using-tauri/SKILL.md) holds the description that routes
    the work to using-tauri and the rules the page records.
[^using-ubuntu-server]: [using-ubuntu-server's SKILL.md](../../skills/stacks/using-ubuntu-server/SKILL.md) holds the description that routes
    the work to using-ubuntu-server and the rules the page records.
[^using-unreal-engine]: [using-unreal-engine's SKILL.md](../../skills/stacks/using-unreal-engine/SKILL.md) holds the description that routes
    the work to using-unreal-engine and the rules the page records.
[^using-vuejs]: [using-vuejs' SKILL.md](../../skills/stacks/using-vuejs/SKILL.md) holds the description that routes
    the work to using-vuejs and the rules the page records.
[^writing-advertising-copy]: [writing-advertising-copy's SKILL.md](../../skills/writing/writing-advertising-copy/SKILL.md) holds the description that routes
    the work to writing-advertising-copy and the rules the page records.
[^writing-agent-instructions]: [writing-agent-instructions' SKILL.md](../../skills/writing/writing-agent-instructions/SKILL.md) holds the description that routes
    the work to writing-agent-instructions and the rules the page records.
[^writing-blog-posts]: [writing-blog-posts' SKILL.md](../../skills/writing/writing-blog-posts/SKILL.md) holds the description that routes
    the work to writing-blog-posts and the rules the page records.
[^writing-bug-tickets]: [writing-bug-tickets' SKILL.md](../../skills/writing/writing-bug-tickets/SKILL.md) holds the description that routes
    the work to writing-bug-tickets and the rules the page records.
[^writing-implementation-plans]: [writing-implementation-plans' SKILL.md](../../skills/writing/writing-implementation-plans/SKILL.md) holds the description that routes
    the work to writing-implementation-plans and the rules the page records.
[^writing-stories]: [writing-stories' SKILL.md](../../skills/writing/writing-stories/SKILL.md) holds the description that routes
    the work to writing-stories and the rules the page records.
[^writing-skills]: [writing-skills' SKILL.md](../../skills/writing/writing-skills/SKILL.md) holds the description that routes
    the work to writing-skills and the rules the page records.
[^writing-social-content]: [writing-social-content's SKILL.md](../../skills/writing/writing-social-content/SKILL.md) holds the description that routes
    the work to writing-social-content and the rules the page records.
[^writing-task-tickets]: [writing-task-tickets' SKILL.md](../../skills/writing/writing-task-tickets/SKILL.md) holds the description that routes
    the work to writing-task-tickets and the rules the page records.
[^writing-docs]: [writing-docs' SKILL.md](../../skills/writing/writing-docs/SKILL.md) holds the description that routes
    the work to writing-docs and the rules the page records.
