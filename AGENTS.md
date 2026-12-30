# AGENTS.md — The Necromancer's Summon

Repository instructions for Codex and other coding agents. These instructions apply throughout this repository unless a more specific, owner-approved instruction file applies. Keep this file concise and aligned with the approved project documents.

## 1. Read the project context first

Before changing code, read the following documents and identify the exact authorized roadmap task:

- [Game Design Document](docs/GAME_DESIGN.md) — gameplay, creative direction and product requirements.
- [Technical Architecture Document](docs/TECHNICAL_ARCHITECTURE.md) — engine, architecture, system ownership, data and engineering contracts.
- [Development Roadmap](docs/DEVELOPMENT_ROADMAP.md) — implementation task IDs, dependencies, scope, deliverables and acceptance gates.

The GDD defines **what** to build, the TAD defines **how** to build it, and the roadmap defines **when and in what order** to build it. Use these documents together with the owner's latest explicit task instructions. Distinguish confirmed decisions from candidates, targets and unresolved benchmark gates. If a task conflicts with an approved decision, a dependency is missing, or the docs are unavailable or inconsistent, report the problem and request clarification before changing the affected system. Do not resolve such conflicts by silently changing the documentation.

This is an original, offline, first-person 3D roguelite for Windows and Linux. Its defining features are momentum-heavy movement, fast aggressive combat, a three-area procedural run (graveyard → town → castle), and Last Rites risk-versus-reward bargains. Preserve its identity: low-poly, configurable PS1-inspired presentation, dark fantasy with dry humor, and a skeleton seeking release from immortality. Do not reproduce specific assets or levels from reference games.

## 2. Scope and workflow

- Inspect the current branch, working tree, existing scenes/scripts, applicable instructions, and task dependencies before implementing. Use existing code rather than rebuilding completed systems.
- Work on exactly the authorized task or explicitly approved task group. The roadmap has granular IDs such as `0A`, `1C` and `4D`. Do not start the next task or phase automatically.
- A dependency must be accepted, not merely present in an unfinished branch. Identify blockers early. Do not assume a proposed feature or test exists.
- Use a reviewable feature branch from the accepted baseline. Follow the branch/worktree already assigned by the owner or Codex; otherwise use a descriptive branch such as `feature/phase-1c-bunny-hop`. Preserve unrelated working-tree changes and never reset or overwrite the owner's work.
- Keep changes as small and cohesive as the task allows. Reuse proven contracts; do not introduce speculative frameworks, unrelated refactors, future-game content, empty scaffolding or unnecessary dependencies.
- Do not merge into `main`, push remote changes, publish builds, change repository visibility/settings, or tag releases without explicit authorization. Never bypass manual review or imply the owner has approved an unreviewed task.
- At each roadmap gate, stop for owner review and required playtests. Automated checks cannot decide whether movement, combat or narrative feel good. Revise within the existing phase if a gate fails.
- Before a major architectural or gameplay deviation, present the reason, alternatives, impact and validation/migration plan. Obtain approval and update the relevant design documents with the approved decision. Do not rewrite the GDD, TAD, roadmap or this file simply to fit implementation behavior.

## 3. Technical baseline and coding conventions

- Use **Godot 4.8-stable, standard edition**, and **typed GDScript**. Pin the engine and matching export templates; do not silently switch versions, languages or engines. Verify the version in the actual execution environment.
- Use **Jolt Physics** for 3D physics. Benchmark **60 Hz and 120 Hz** in the movement prototype before selecting the production physics rate. Benchmark **Compatibility, Mobile and Forward+** before selecting the production renderer. Treat any initial defaults as provisional until decisions are recorded. Do not claim benchmarks or hardware support without evidence.
- Compose reusable Godot scenes and narrowly scoped components; use limited inheritance, explicit references and local signals. A small number of justified Autoloads is acceptable, not a global service/event bus for every feature.
- Keep custom Resource definitions separate from mutable runtime state; treat shared definitions as read-only. Use stable content IDs instead of display names, node instance IDs or resource paths for durable identity. Validate missing/duplicate content IDs and references.
- Use explicit parameter, return and field types for gameplay interfaces. Prefer `snake_case` filenames, variables and functions; `PascalCase` classes/scene node names; `UPPER_SNAKE_CASE` constants. Follow existing feature-local conventions where compatible with the TAD.
- Organize by feature (`player/`, `combat/`, `weapons/`, `enemies/`, `world/`, `progression/`, `run/`, `persistence/`, `ui/`, `tests/`, `assets/`). Add folders, files and components when needed, not all at once. A truly shared component may belong in `core/`.
- Use explicit methods to request actions and scoped signals to announce committed results. Keep gameplay authority separate from animation, HUD, effects and audio. Avoid hidden side effects, scattered stat arithmetic and multiple writers of authoritative state.
- Write readable, purpose-driven code with meaningful names and comments for non-obvious invariants or calculations. Use data Resources for tunable values rather than magic numbers; avoid unnecessary abstractions.
- Prefer portable project-relative paths (`res://`, `user://` as appropriate) and case-consistent filenames. Do not commit host-specific installation paths, generated `.godot/` cache, local saves, credentials or unnecessary binaries. Track source scenes, resources, necessary import metadata and persistent Godot UID sidecars. Use Git LFS only when justified and approved.

## 4. Gameplay and world invariants

### Movement and combat

- Maintain one authoritative physical movement controller (CharacterBody3D and fixed physics ticks). Other layers submit typed intents, constraints or impulses. Separate movement, traversal, combat and condition states; explicitly arbitrate transitions and cancellations. Collapse overrides gameplay actions once.
- Hold jump for automatic consecutive hops; skilled timing and strafing improve momentum. Maintain frame-rate-aware tuning and reliable collisions. Advanced traversal challenges are optional, with lost reward opportunity rather than additional challenge-imposed punishment on failure. Do not require them to finish the normal route.
- Support one selected core weapon plus one quick-use secondary slot. Initial core: longsword. Initial secondaries: hand crossbow and throwing daggers; secondary replacement must clean up old runtime state. Respect controlled cancellation windows. Defense is mainly movement plus weapon-specific blocking/parrying, not a universal parry or stamina system.
- Attack execution is gameplay/data-timed, with synchronized animation. Use swept melee volumes/trajectory samples and ranged projectiles; validate occlusion, collision layers and hit deduplication per attack instance unless an explicit multi-hit rule applies. Animation events are not independent damage authority.
- Damage resolution, health/integrity and recovery have explicit owners. Support combat recovery and environmental healing. Route modifiers through centralized stats with identifiable sources, explicit stacking and cleanup. Feedback follows authoritative results.
- Enemies use reusable finite state machines; bosses have dedicated phase controllers. Define readable telegraphs/recovery and legitimate death/completion events. Never simulate a kill just because an actor was freed or unreachable.

### Procedural areas and run progression

- Generate a logical graph first, then place compatible authored modules using grid-aligned sockets. Load one complete gameplay area at a time; guarantee a basic-movement path through valid progression gates to the boss. Validate connectivity, footprints, clearance, spawns and navigation; use bounded retries and a validated fallback. Report technical failure if even fallback is invalid.
- Use independent versioned seeded streams for layouts, encounters, rewards and effects; isolate cosmetic RNG. Save reconstructible procedural identity, but never promise deterministic physics/replays across platforms. Resolve encounter template variations on activation once; validate pre-authored module navigation meshes, connections and explicit links before enemy activation.
- Support mandatory and optional encounters, idempotent completion/reward claims and discovered-only 2D map data. Do not reveal undiscovered secrets or let invalid encounters softlock required progression.
- Keep fixed area-based difficulty with optional Last Rites risk increases, not automatic time-based difficulty escalation. Ordinary upgrades use rarity and explicit unique/stacking rules; modular effects have scoped listeners, source IDs, bounded triggers and cleanup.
- Guarantee one Last Rites altar opportunity per area with rare hidden alternatives. At most **one accepted rite per area** (three in a normal full run). Fully disclose benefit and cost, allow decline without consuming acceptance, and atomically apply reward and penalty. A hidden altar never bypasses the acceptance limit. Earlier rites persist through the run; do not reroll past completed encounters.
- Keep permanent **Soul Fragments** distinct from temporary **Kingdom Coin**. Milestones unlock purchase eligibility, not ownership. Commit permanent rewards idempotently; discard temporary build, coins and effects when the run ends. Preserve appropriate run state across safe transitions.
- A safe transition gives one free choice between healing and an upgrade plus optional purchases. Record offers and consumed/claimed identities to prevent duplicate claims or rerolls on reopen/resume. Sanctuary is a permanent hub, not an arbitrary in-run checkpoint.

### Persistence, UI and presentation

- Use versioned, validated JSON with separate permanent profile and suspended-run data; one profile initially. Suspend only at permitted safe transitions; initial strict policy forfeits interrupted active attempts outside a valid suspension. Re-evaluate crash recovery before release, not by adding automatic checkpoints now.
- Use stable IDs, compatible content/generator revisions and lossless seed serialization; never serialize live scene objects as save data. Test reliable writes, migrations, corruption and cross-file consistency. Consume a suspension before resuming control and invalidate terminal/consumed generations; stale backups must not resurrect runs or duplicate rewards.
- Build scene-based Godot Controls with lightweight presenters and local signals. UI requests actions; authoritative owners perform mutations. The minimap draws discovered-module graph data, not an overhead 3D camera. Controller support begins after initial combat prototype approval (Phase 2), not in Phase 10 alone.
- Use configurable camera/retro effects and readable cues. Test basic play with effects/audio disabled. Use original or appropriately licensed art, sound and music with provenance; preserve gothic medieval atmosphere and aggressive electronic percussion direction without copying existing works. Graybox/placeholder visuals are expected before the vertical slice.
- Profile representative scenes before optimizing. Optimize measured bottlenecks; do not add streaming, object pooling or complex infrastructure merely because the game may grow.

## 5. Validation and testing

Use the pinned Godot editor executable available in the current environment (on Windows the console executable or its absolute path may be necessary). Verify the project root and run the appropriate checks for each task.

```bash
godot --version
godot --headless --path . --import
```

The second command applies once `project.godot` exists. Imports alone are not a complete test suite. During roadmap Task 0C, evaluate GUT and GdUnit4 compatibility with the pinned engine, select a validated option with owner approval or document a minimal native harness, and record the exact test command in README or the repository's designated validation instructions. Do not assume either plugin is installed, upgrade it silently, or invent a test command. Until Task 0C, report which smoke checks can be performed.

- For each implemented feature, add or update appropriate unit and/or integration tests. Include negative cases as well as successful paths; preserve existing regression coverage. Use controlled fixtures and explicit seeds, not flaky render timing or promises of bit-identical cross-platform simulation.
- Run relevant existing automated tests plus headless import before declaring readiness. Inspect actual errors, warnings relevant to the change, test counts and exit status. Zero tests, an import error, or unavailable dependencies are not a passing validation.
- PR CI must run headless project validation and the documented tests on feature branches. Pin engine and dependencies; report actual CI status. Smoke-test exported Windows/Linux builds at applicable roadmap milestones; never claim both platforms were tested if only one was available.
- For gameplay work, provide or update a dedicated manual sandbox and clear reset/reproduction instructions. Essential checkpoints: movement feel/physics robustness, hit timing/defense, navigation/AI, procedural gate reachability/fallback, reward and rite uniqueness, run lifecycle and persistence.
- For saves, use isolated disposable fixture directories or an approved test profile. Do not modify actual user saves, purge unrelated files, or store secrets in logs. Keep developer cheats and debug tooling out of release exports.
- Treat crashes, unwinnable required paths, lost permanent progress, duplicate rewards, impossible terminal states, stale suspension revival or blocking input locks as gate blockers. Report unresolved failures honestly and do not advance on a blocked dependency.

## 6. Completion and handoff

Before finishing, inspect the diff and confirm the changes meet only the requested task. Review against the GDD/TAD and task's acceptance criteria, and update documented commands/decisions where appropriate. Report actual outcomes, not estimated success. If Godot, the test runner, controller hardware, target OS or required assets are unavailable, say exactly what could and could not be verified and provide safe reproduction steps. Do not mark a task accepted without owner review.

Use this completion format:

```text
Task: [roadmap ID and title]
Branch / PR: [actual branch; PR only if created]
Dependencies checked:
Implemented:
Changed files:
Automated checks: [commands, results, test counts]
Manual checks completed:
How to playtest / reproduce:
Known issues / unrun checks:
Open decisions / deviations requiring approval:
Ready for owner review: [yes/no, with blockers if any]
```

Stop at the authorized task's boundary. Recommend the next task only if its prerequisites are satisfied; do not begin it until the owner explicitly authorizes it.
