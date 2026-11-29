---
title: using-unreal-engine
subtitle: Unreal Engine C++ and tooling, the layer and engine owner each piece of work belongs to, lifetimes, assets and saves, network authority, and meshes imported from Blender
intent: |
  using-unreal-engine exists so that Unreal code an agent writes lands in the layer and engine owner
  that should hold it, keeps any engine-free domain layer free of engine objects, and is proved by
  the repository's full build and tests rather than by an editor session.
---

**`using-unreal-engine`** is the catalog's skill for Unreal Engine code and tooling: writing,
reviewing, debugging, building, testing, profiling and packaging it.[^description] using-unreal-engine
has an agent respect the host project's architecture, keep engine objects out of any declared
engine-free domain layer, and make the presentation, input, editor tooling and persistence boundaries
explicit.[^opening] Plain C++ with no Unreal boundary belongs to
[using-cpp](using-cpp.md).[^description][^cpp]

## Scope

using-unreal-engine covers Unreal C++, gameplay framework ownership, modules and plugins, UBT and UHT,
reflection, UObject and Actor lifetime, Blueprint APIs, assets and mesh import from Blender, glTF or
FBX, configuration, saves, replication, editor tooling, and Automation tests.[^description]
using-unreal-engine supplies version-aware engine boundaries and checks each engine API against the
installed engine's headers and release notes.[^description][^sources]

## Neighboring work

using-unreal-engine stops at plain C++ with no Unreal boundary, and other skills own the Unreal work
closest to it.[^description] The nearby work has one owner each:

| Work | Owner |
|---|---|
| Plain C++: ownership, undefined behavior, CMake and sanitizers with no Unreal boundary | [using-cpp](using-cpp.md)[^cpp] |
| Player-facing HUDs, menus, UMG and CommonUI | [game-unreal-ui](game-unreal-ui.md)[^ui] |
| World-generation tooling: Landscape, PCG, World Partition, HLOD and navigation | [game-unreal-worlds](game-unreal-worlds.md)[^worlds] |
| Authoring and exporting a mesh in Blender before it reaches Unreal | [using-blender](using-blender.md)[^blender][^handoff] |
| Engine-agnostic runtime architecture: fixed-step loops, commands, replays and save boundaries | [game-runtimes](game-runtimes.md)[^runtimes] |

## Requirements

| ID | Requirement | Enforced in | Proven by |
|---|---|---|---|
| R1 | using-unreal-engine reads the repository's rules and confirms the declared and installed engine version before choosing an Unreal type or API, and never enables a plugin, adds a dependency or changes the engine version without the approval the repository requires. | [Ground the change](../../skills/stacks/using-unreal-engine/SKILL.md#ground-the-change) | Not yet measured |
| R2 | using-unreal-engine keeps engine objects out of a declared engine-free domain layer and puts each piece of work in its owning module: domain, runtime adapter or editor. | [Put work in the owning layer](../../skills/stacks/using-unreal-engine/SKILL.md#put-work-in-the-owning-layer) | Not yet measured |
| R3 | using-unreal-engine picks the narrowest engine owner for the need, such as a game mode, player state, component, subsystem or data asset, and never an Actor, singleton or GameInstance only because it is easy to reach. | [Choose the narrowest correct engine owner](../../skills/stacks/using-unreal-engine/SKILL.md#choose-the-narrowest-correct-engine-owner), [gameplay-architecture.md, Select by lifetime, authority, and representation](../../skills/stacks/using-unreal-engine/references/gameplay-architecture.md#select-by-lifetime-authority-and-representation) | Not yet measured |
| R4 | using-unreal-engine keeps dependencies private unless a public header exposes the type, keeps editor-only code out of the Game target, and treats the repository's full build as the UBT, UHT, compile and link proof. | [Keep the module graph honest](../../skills/stacks/using-unreal-engine/SKILL.md#keep-the-module-graph-honest) | Not yet measured |
| R5 | using-unreal-engine holds a strong UObject member as a `UPROPERTY()` `TObjectPtr`, never allocates a UObject with `new` or manages it with Unreal shared pointers, and releases every delegate binding in the owner's end hook. | [Make engine lifetime explicit](../../skills/stacks/using-unreal-engine/SKILL.md#make-engine-lifetime-explicit) | Not yet measured |
| R6 | using-unreal-engine gives saved data an explicit schema version and migration path, and validates corrupt, missing, older and newer data without partially changing the live world. | [Treat assets, settings, and saves as contracts](../../skills/stacks/using-unreal-engine/SKILL.md#treat-assets-settings-and-saves-as-contracts), [assets-config-and-persistence.md, Version and migrate saves](../../skills/stacks/using-unreal-engine/references/assets-config-and-persistence.md#version-and-migrate-saves) | Not yet measured |
| R7 | using-unreal-engine moves or renames an asset or reflected symbol through Unreal-aware tooling, fixes redirectors, adds Core Redirects where serialized assets depend on the old name, and validates unloaded referencers. | [Treat assets, settings, and saves as contracts](../../skills/stacks/using-unreal-engine/SKILL.md#treat-assets-settings-and-saves-as-contracts), [assets-config-and-persistence.md, Rename without losing serialized references](../../skills/stacks/using-unreal-engine/references/assets-config-and-persistence.md#rename-without-losing-serialized-references) | Not yet measured |
| R8 | using-unreal-engine keeps gameplay state authoritative on the server, treats every client request as untrusted input, and tests the network paths the behavior can reach beyond a single-process PIE run. | [Preserve authority in networked code](../../skills/stacks/using-unreal-engine/SKILL.md#preserve-authority-in-networked-code), [networking-diagnostics-and-delivery.md, Design network behavior from authority](../../skills/stacks/using-unreal-engine/references/networking-diagnostics-and-delivery.md#design-network-behavior-from-authority) | Not yet measured |
| R9 | using-unreal-engine proves a change with the smallest Automation filter, confirming in the log that at least one test ran, and with a cook, package or target session when assets, loading, configuration, networking or platform behavior changed. | [Prove the boundary](../../skills/stacks/using-unreal-engine/SKILL.md#prove-the-boundary) | Not yet measured |
| R10 | using-unreal-engine measures performance on a non-Debug, cooked build, never in the editor. | [Choose Unreal evidence](../../skills/stacks/using-unreal-engine/SKILL.md#choose-unreal-evidence) | Not yet measured |
| R11 | using-unreal-engine verifies a mesh imported from Blender with an automation test on the imported asset: dimensions, pivot, sections, material slot names, and triangle count. | [blender-handoff.md, Verify in the engine, not in Blender](../../skills/stacks/using-unreal-engine/references/blender-handoff.md#verify-in-the-engine-not-in-blender) | Not yet measured |
| R12 | using-unreal-engine loads for Unreal Engine code and tooling, and stays out of plain C++ with no Unreal boundary. | [SKILL.md description](../../skills/stacks/using-unreal-engine/SKILL.md) | Not yet measured |

## Protected requirements

using-unreal-engine protects four requirements: a security rule, an approval gate and two guards
against losing data.

- **R1, no plugin, dependency or engine version changed without approval.**
  [Ground the change](../../skills/stacks/using-unreal-engine/SKILL.md#ground-the-change) requires the approval the host repository asks for and
  gives no further reason.
- **R8, server authority.** [Preserve authority in networked code](../../skills/stacks/using-unreal-engine/SKILL.md#preserve-authority-in-networked-code)
  gives the reason: a client request is untrusted
  input, including when it arrives through a Server RPC.
- **R6, versioned saves applied whole.** using-unreal-engine's
  [assets-config-and-persistence.md, Version and migrate saves](../../skills/stacks/using-unreal-engine/references/assets-config-and-persistence.md#version-and-migrate-saves) gives
  the reason:
  unsupported newer or corrupt data is rejected or safely preserved, never partially applied.
- **R7, renames that keep serialized references.** using-unreal-engine's
  [assets-config-and-persistence.md, Rename without losing serialized references](../../skills/stacks/using-unreal-engine/references/assets-config-and-persistence.md#rename-without-losing-serialized-references)
  gives the reason:
  a loaded editor session is not proof that disk references migrated.

## Benchmark history

using-unreal-engine has no recorded result in
[Benchmark history](../reports/benchmarks.md#using-unreal-engine): the catalog holds no
`bench/using-unreal-engine/` cases, validation record or result.[^bench]

## Known gaps

using-unreal-engine has never been benchmarked and has no case, so all twelve requirements are not
yet measured, routing included.[^bench] No case builds an Unreal project, runs an Automation filter or
exercises a network session.

[^description]: [SKILL.md, description](../../skills/stacks/using-unreal-engine/SKILL.md) loads
    using-unreal-engine for Unreal Engine code and tooling, lists the areas it covers, says it supplies
    version-aware engine boundaries while preserving an engine-free domain layer, and declines plain
    C++ with no Unreal boundary.
[^opening]: [SKILL.md, opening](../../skills/stacks/using-unreal-engine/SKILL.md#use-unreal-engine)
    has the agent respect the host architecture and keep engine objects out of an engine-free domain
    layer.
[^sources]: [SKILL.md, Prove the boundary](../../skills/stacks/using-unreal-engine/SKILL.md#prove-the-boundary)
    sends the agent to the UE 5.8 source map and prefers the installed engine's headers and release
    notes when a page conflicts with the pinned API.
[^cpp]: [using-cpp's SKILL.md](../../skills/stacks/using-cpp/SKILL.md) loads for writing, reviewing and
    building C++.
[^ui]: [game-unreal-ui's SKILL.md](../../skills/games/game-unreal-ui/SKILL.md) loads for player-facing
    Unreal HUDs, menus, UMG and CommonUI.
[^worlds]: [game-unreal-worlds' SKILL.md](../../skills/games/game-unreal-worlds/SKILL.md) loads for
    Unreal world-generation tooling.
[^blender]: [using-blender's SKILL.md](../../skills/stacks/using-blender/SKILL.md) loads for building
    and exporting geometry in Blender, and declines engine-side import settings.
[^handoff]: [blender-handoff.md](../../skills/stacks/using-unreal-engine/references/blender-handoff.md#taking-a-mesh-from-blender-into-unreal)
    leaves authoring and exporting the mesh to Blender-side work and owns what Unreal does with the
    file.
[^runtimes]: [game-runtimes' SKILL.md](../../skills/games/game-runtimes/SKILL.md) loads for
    engine-agnostic gameplay runtime architecture.
[^bench]: [`scripts/bench-status.sh`](../../scripts/bench-status.sh) run with `--due` lists
    using-unreal-engine as `never` with `no result recorded`, and [`bench/`](../../bench/) holds no
    using-unreal-engine folder.
