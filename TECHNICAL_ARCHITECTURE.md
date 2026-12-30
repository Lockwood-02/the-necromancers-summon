# The Necromancer’s Summon

## Technical Architecture Document

**Version:** 1.0  
**Date:** December 29, 2026  
**Status:** Approved architecture baseline — implementation and technical validation pending  
**Companion:** `GAME_DESIGN.md` (Game Design Document v1.0)  
**Engine:** Godot 4.8-stable  
**Platforms:** Windows and Linux

---

## 1. Purpose and authority

This document consolidates the four technical architecture workshops for *The Necromancer’s Summon*. It establishes the boundaries, ownership rules, implementation strategy, validation gates and engineering practices for developing the game with Codex. It does not assert that a repository, playable build or automated test suite already exists.

- **Confirmed:** a technical or design decision explicitly selected by the project owner.
- **Contract:** a proposed implementation rule derived from confirmed decisions; use as the initial architecture unless a documented technical reason requires revision.
- **Candidate:** a suggested name, data shape, threshold or tool which may change after testing.
- **Open / benchmark gate:** a choice that must be measured or approved before it is finalized.

The GDD defines what the game should deliver; this document defines how the software should be organized and why. Where the GDD leaves an engineering question open, the confirmed technical decisions here resolve it. If gameplay and technical requirements conflict, raise the conflict rather than silently changing either document. The future `DEVELOPMENT_ROADMAP.md` will define task-sized implementation phases and acceptance criteria; `AGENTS.md` will convey repository-specific implementation instructions to Codex.

### 1.1 Architectural priorities

1. Movement and combat responsiveness take precedence over decorative effects or feature breadth.
2. Gameplay rules have explicit authoritative owners; presentation never independently awards damage, currency or progression.
3. Hand-authored content and seeded procedural systems must combine reliably and be debuggable.
4. New weapons, enemies, rooms, upgrades and rites should generally reuse existing systems rather than require global rewrites.
5. Permanent progression, current attempt state and authored content remain separate.
6. Validate risky systems in isolated sandboxes before integrating them into a complete run.
7. Prefer the simplest measured solution over speculative optimization or elaborate frameworks.

### 1.2 Product constraints

The game is an offline, single-player first-person roguelite (working scope). A successful attempt takes approximately 30–45 minutes and travels through the graveyard, town and castle. Each area consists of connected authored modules, randomized placement, mandatory and optional encounters, a guaranteed Last Rites opportunity, rare hidden alternatives and an area boss. Safe transitions separate areas.

The player begins at a persistent sanctuary, chooses one core weapon and one secondary, and builds a temporary loadout through exploration, combat and Last Rites. The longitudinal architecture must support weapon unlocks, milestone purchases, alternative bosses, sanctuary growth, additional endings and postgame modifiers without requiring these systems to be fully populated in the first slice. The first vertical slice is limited to the graveyard, longsword, hand crossbow and throwing daggers, one boss and representative progression.

Networking, multiplayer, distributed services, general-purpose mod support and fully open-world streaming are not baseline requirements. Do not build for these hypothetical features at the expense of the initial experience.

## 2. Technology baseline and decisions

| Domain | Confirmed approach | Validation / constraints |
|---|---|---|
| Engine | Pin Godot 4.8-stable | Same engine/editor and export template version across development and CI; upgrade deliberately |
| Language | Typed GDScript | Use explicit types for public interfaces, state and content contracts; avoid unnecessary dynamic dispatch |
| Renderer | Benchmark Compatibility, Mobile and Forward+ | Select production renderer only after comparable prototype tests |
| 3D physics | Jolt Physics | Verify project backend and behavior in the pinned version on both platforms |
| Physics frequency | Benchmark 60 Hz and 120 Hz | Choose based on responsiveness, collision reliability and measured CPU/frame costs |
| Architecture | Component-based scenes, limited inheritance | Small reusable components with explicit dependencies; no universal entity superclass |
| Content | Custom Godot Resources with separate runtime state | Immutable-by-convention shared definitions; runtime instances own mutable data |
| Test strategy | Automated tests and manual sandboxes | Evaluate GUT and GdUnit4 compatibility before adoption |
| Source control | Feature branches, manual review before merge | Headless validation and tests on feature-branch PRs |
| Persistence | Versioned JSON, separate permanent and suspended-run data | One initial profile; strict safe-point suspension initially |
| Optimization | Profile representative scenes; optimize measured bottlenecks | No early speculative pooling or world streaming requirement |

The engine version selected here supersedes the GDD's generic Godot 4.x placeholder. Phase 0 must verify that the exact stable engine and matching templates are installed and record the resolution in the repository. An unavailable or incompatible dependency is a blocker to resolve with the owner, not permission to substitute a version silently.

## 3. Project structure and naming

The following is a proposed feature-oriented structure. Create directories and scripts only when needed by an implementation phase. Paths are conventions, not a requirement for empty scaffolding.

```text
project.godot
AGENTS.md
README.md
docs/
  GAME_DESIGN.md
  TECHNICAL_ARCHITECTURE.md
  DEVELOPMENT_ROADMAP.md
  decisions/
core/
  autoloads/
  components/
  resources/
  utilities/
player/
  movement/
  traversal/
  camera/
  input/
combat/
  damage/
  hitboxes/
  effects/
  projectiles/
weapons/
  core/longsword/
  secondary/hand_crossbow/
  secondary/throwing_daggers/
  shared/
enemies/
  shared/
  graveyard/
  town/
  castle/
  bosses/
progression/
  upgrades/
  last_rites/
  currency/
  unlocks/
world/
  generation/
  encounters/
  sanctuary/
  graveyard/
  town/
  castle/
  transitions/
run/
persistence/
ui/
  hud/
  map/
  menus/
assets/
  models/
  textures/
  materials/
  shaders/
  audio/
tests/
  unit/
  integration/
  sandboxes/
.github/workflows/
```

Use `snake_case` file names, methods and variables; `PascalCase` class names and scene node names where useful; constants in `UPPER_SNAKE_CASE`. Keep feature-specific scenes, Resources and scripts close to their feature. Shared code enters `core/` only when it has a genuinely reusable responsibility. Prefer descriptive domain terms from the GDD.

Use stable content IDs such as `weapon.longsword`, `secondary.hand_crossbow`, `area.graveyard` and `rite.example` (illustrative). Do not use display names, transient node names or resource paths as persistent gameplay identity. Names and paths can change without invalidating IDs. Document renames and migrations.

## 4. Runtime structure and ownership

### 4.1 Scene/component model

Compose player, enemies, interactables, weapons and world modules from scenes containing narrowly scoped components. Limit inheritance to shared behavior with a clear substitutability relationship. Prefer ordinary nodes, Resources and typed data objects over a custom entity-component-system framework. Components receive references to their actual collaborators via scene configuration or explicit initialization and validate mandatory dependencies.

Example conceptual scene:

```text
GameRoot
  Sanctuary / RunController / EndOfRunView (active flow)
  ScreenLayer (Control / CanvasLayer)
RunController
  Player (persistent within this run)
    CharacterBody3D movement owner
      CollisionShape3D
      CameraPivot / Camera3D
      WeaponView
    InputAdapter
    MovementController
    TraversalController
    CombatController
    StatsComponent
    HealthComponent
    InteractionController
  ActiveArea or SafeTransition
    Modules / EncounterControllers / Navigation / Rewards
  Run-scoped effects and progression
```

This is illustrative; the actual Player root can itself be the CharacterBody3D. The movement controller is the only writer of its physical movement. Area-local objects are freed when the area unloads.

### 4.2 Ownership and lifetime

| Owner | Authoritative responsibility | Lifetime |
|---|---|---|
| GameManager / flow root | Boot, menus, sanctuary, start/resume/end requests; orchestration | Application |
| SaveManager | Validated profile/suspend serialization, migrations and durable commits | Application |
| SettingsManager | User settings and applying supported settings | Application |
| ContentRegistry | Validated lookup of stable IDs to authored definitions | Application |
| AudioManager (candidate) | Music transitions and global bus configuration, not individual combat decisions | Application |
| RunController | Attempt lifecycle, RunState, area changes, terminal outcome | Active attempt |
| AreaController | Active area manifest, room activation, navigation and area-local encounters | Active area |
| EncounterController | Registered roster, gates, activation/completion and reward entitlement | Individual encounter |
| Player and individual enemy components | Movement, attack execution, health and actor-specific effects | Actor |
| Profile progression service | Milestones, permanent currency, unlock and discovery transactions | Loaded profile |
| UI presenter | Display model and request forwarding, never gameplay authority | Screen / view |

The first five entries are candidates for a small Autoload set (some may instead live on the root). Do not turn every manager or feature into an Autoload. Run-scoped services must not leak into subsequent attempts. On teardown disconnect listeners, remove effects and clear references to freed scene nodes.

### 4.3 Communication

**Confirmed:** explicit method calls and locally scoped signals. A command has an identifiable receiver and result (for example, requesting a secondary attack or accepting a rite). Signals announce facts already committed by the owner (for example, integrity changed, encounter completed). Connect listeners with an appropriate lifetime. There is no global event bus for unrelated features and no use of UI nodes as service locators.

Keep dependencies directed from coordinators to domain services and actors; dependent views consume snapshots and events. Resolve actions at one authority, avoid cyclic callbacks, and never allow every listener independently to grant the same reward.

```mermaid
flowchart TD
    A[Input adapter or UI] --> B[Authoritative controller]
    B --> C[Domain rules and runtime state]
    C --> D[Committed result or local signal]
    D --> E[Presenters and effects]
    C --> F[Persistence boundary when permitted]
```

The diagram represents dependency flow, not a requirement for a generic command framework.

## 5. Data model and content pipeline

### 5.1 Definitions versus runtime data

**Confirmed:** custom Godot Resources define reusable content; runtime state is stored separately. Treat loaded definitions as read-only by convention. Godot Resources may be shared between instances, so mutating a definition's cooldown, health, upgrade stacks or damage during a run may unintentionally change other actors or future attempts. Mutable state should be explicitly instantiated and initialized. If a Resource must be duplicated, verify nested mutable data rather than assuming a shallow copy is sufficient.

| Candidate definition | Representative metadata |
|---|---|
| MovementConfig | Speeds, acceleration, friction, hop buffer, dash / slide / traversal tuning |
| WeaponDefinition | Stable ID, name, role, view/behavior association and supported attacks |
| AttackDefinition | Timing phases, damage, range, volumes, repeat-hit policy, cancel and defense rules |
| EnemyDefinition | Stats, attacks, movement/AI settings, eligible area and encounter tags |
| UpgradeDefinition | Rarity, eligibility, stacking policy, stat modifiers and effect definitions |
| LastRiteDefinition | Disclosed beneficial and adverse effects, prerequisites, tags and exclusions |
| RoomDefinition | Module scene, footprint, sockets, room role, marker metadata |
| EncounterDefinition | Eligible area/room tags, roster templates, variations, difficulty and rewards |
| AreaDefinition | Module pool, graph constraints, enemy/boss pools, altar and transition requirements |

Runtime state includes `WeaponRuntime`, `StatsState`, `AttackInstance`, `EffectInstance`, `EncounterState`, `AreaManifest`, `RunState`, and `ProfileData` (candidate names). Store values and IDs, not live nodes or callables, in checkpoint snapshots. Keep Runtime-to-definition lookup explicit.

Validate duplicates, missing references, incompatible tags, invalid probabilities, stack caps, socket metadata and missing required assets before use. Failed content validation must produce actionable diagnostics identifying the definition and field. Build a content registry only as needed; do not load every high-resolution asset at boot merely to discover metadata. Content revisioning must make incompatible saved runs detectable.

## 6. Player movement, input and camera

### 6.1 Movement authority

**Confirmed:** momentum-heavy movement; hold jump to hop automatically, with skilled timing and strafing optimizing speed. Physics runs at a fixed rate selected by benchmark. Use Jolt and a CharacterBody3D-based controller with a capsule or suitable validated collision shape. Only the movement authority writes physical velocity and invokes the primary motion integration each physics tick. Dash, knockback, traversal and combat submit typed movement requests, constraints or impulses.

Maintain horizontal and vertical movement intentionally; implement friction, acceleration, projection against desired directions, gravity and landing rules using elapsed fixed-step time. Avoid per-tick tuning that doubles acceleration at 120 Hz. Air control and automatic hopping must not erase the reward for skillful movement. Exact tuning is a playtest decision, not a fixed specification.

The desired initial traversal repertoire follows the GDD: sprinting, jump/auto-hop, air strafing, sliding, dashing and wall-jump behavior. Mantling is a candidate to prototype where required; do not introduce compulsory advanced movement routes. Optional traversal failure removes the reward opportunity without additional punishment imposed by the challenge. Design appropriate reset routes and test recovery.

### 6.2 Layered state model

**Confirmed:** layered movement, traversal, combat and condition states. Independent layers express simultaneous capabilities without an exponential combination of states.

| Layer | Example states (not exhaustive) | Authority |
|---|---|---|
| Locomotion | Grounded, airborne; posture where relevant | Movement controller |
| Traversal | None, sliding, dashing, wall jump, mantling candidate | Traversal controller requesting movement constraints |
| Combat | Ready, wind-up, active, recovery, guard/parry, secondary action | Combat controller |
| Condition | Alive, collapsed; status constraints as needed | Health / condition owner |

Define explicit transition guards, priorities and cancellation windows. Terminal collapse overrides all actions, interrupts attacks, disables control and requests the end-run flow once. A valid traversal action can constrain another action only according to documented rules. Attacks that move the player request an impulse through the movement controller; hit reactions and environmental forces use the same channel. Determine whether events are simultaneous or queued at tick boundaries; use a reproducible order. Avoid several controllers independently overwriting velocity or visual state.

### 6.3 Input, camera and feedback

Use semantic InputMap actions (move, look, jump, sprint, slide, dash, primary, special/defense, secondary, interact, pause, map). Separate device-specific sampling from normalized intent and action edges. Buffer eligible presses briefly against the physics tick; automatic hop uses held state and a valid landing. Do not swallow inputs on high-refresh-rate displays or duplicate one press across ticks. Suppress gameplay actions while a menu, safe interaction or pause context owns input and clear stale edges when returning to gameplay.

Mouse look, camera collision where relevant, interpolation, head bob, viewmodel movement, camera shake and speed effects are presentation concerns. Physics is not driven from render delta; evaluate interpolation and input latency at both candidate tick rates. Camera feedback must be configurable and not interfere with hits, aiming or collision. Initial keyboard/mouse interface must be rebindable; implement controller support after the initial combat prototype, keeping the intent interface device-independent from the beginning.

### 6.4 Movement benchmark and sandbox

Create a dedicated graybox movement course with flat lanes, stairs, slopes, low ceilings, corners, platforms, walls, jumps, challenge resets and repeated tasks. Instrument speed, acceleration, ground/contact state, active layers, jump buffering, time-to-target and relevant CPU metrics. Compare 60 Hz with 120 Hz using the same movement config, input sequences and hardware, then retune if numerical behavior differs. Evaluate collision tunneling, slope behavior, corner snagging, landing/hop consistency and perceived camera latency at varied render rates. Record results and choose only after the owner approves movement feel. Higher tick rate is not automatically better and seeded layouts do not imply deterministic physics.

## 7. Combat architecture

### 7.1 Weapon and action model

The core slot and secondary slot each reference an authored weapon definition plus an individual runtime instance. Equip from the sanctuary; keep the core for the attempt, with secondary replacements where allowed by the GDD. The longsword is first; the hand crossbow and throwing daggers are the initial secondary options. Separate weapon presentation (first-person models, audio and animations) from action execution and gameplay state.

A reusable AttackExecutor evaluates attack timing and eligibility; specialized weapon behavior may provide trajectories or effect rules via a narrow interface. The core weapon defines its weapon-specific defense. Quick-use secondary actions temporarily perform a defined combat action and return to the core slot without a mandatory equipment-screen switch. They obey explicit cancel windows and share the same action arbitration as other attacks. Prevent unlimited cancellations or overlapping incompatible attacks. Ammo, charges, cooldowns, combo timing and special move costs remain content/balance decisions.

### 7.2 Attack timing and hit detection

**Confirmed:** data-driven gameplay timing with animation synchronized to it; hybrid melee sweeps/volumes and ranged projectiles. Define wind-up, active windows, recovery, permitted cancel windows and guard/parry windows in data, in time units rather than render frames. The game advances the authoritative attack instance on physics ticks. Animation plays or adjusts to match its state; animation events may trigger cosmetic cues, but never independently authorize damage. If an attack spans multiple tick intervals, sample the active interval so a short window cannot be silently skipped.

For melee, evaluate gameplay-timed volumes or swept shapes along the intended blade/contact trajectory. Use multiple samples as necessary for curved paths, and validate fast swings and movement. Check world obstruction and collision masks so attacking through walls, friendly hits or duplicate hurtboxes do not award unintended damage. Each attack instance records target IDs already hit unless an explicitly defined multi-hit rule permits additional hits. Ranged attacks instantiate projectiles with authoritative velocity, lifespan and impact policy; perform swept collision or another validated solution for fast projectiles. Free expired projectiles and handle obstruction correctly.

Separate hurtboxes (damage reception), hit detection (attack candidates), world collision and interaction layers. Define a central collision-layer/mask table during the prototype and test that layers do not accidentally interact. Visual hit markers, particles, sound and decals respond to resolved results rather than broad collision overlap alone.

### 7.3 Damage, defense and health

A typed damage request carries attacker/target references for immediate resolution, attack instance identity, damage category, base amount and contextual flags. The damage resolver applies eligibility, weapon-specific blocking/parrying and relevant stats/effects in a defined order, then delegates final integrity mutation to the health owner. Resolve death/collapse only once, and publish a typed result including applied damage, defended outcome and any permitted hit reaction. Movement impulses are submitted through movement authority.

```mermaid
flowchart LR
    A[Attack data and timeline] --> B[Hit candidates]
    B --> C[Damage resolver]
    C --> D[Defense and modifiers]
    D --> E[Health authority]
    E --> F[Resolved result]
    F --> G[Feedback and reward eligibility]
```

Movement is the main defense; weapon-specific guard/parry rules complement it. Do not assume a universal stamina system, invulnerability roll or block. Support both combat-based and environmental recovery through the health API. Clamp integrity according to current maximum; changes to maximum integrity require an explicit policy rather than implicit healing. The exact recovery triggers, damage formula, invulnerability rules, parry timing and health values must be validated in the combat sandbox.

### 7.4 Stats and effects

**Confirmed:** centralized stat calculation with identifiable modifier sources; upgrades use statistical modifiers and modular event-driven effects. A StatsComponent owns base stats and a set of modifiers identified by effect source, instance and stat ID. A candidate default pipeline is:

```text
computed = (base + sum(flat)) × (1 + sum(additive_percent))
           × product(multiplicative_factors)
final = apply_stat_specific_bounds_and_rounding(computed)
```

Document ordering, rounding, clamping and nonstandard semantics for probabilities, discrete counts, cooldowns and special mechanics. Recompute dirty stats on change and avoid repeatedly multiplying an already modified value. Modifier ownership must allow removing a particular source on unequip, effect expiry, run termination or replacement without deleting other sources. Stable source IDs and stack limits prevent accidental duplicate application.

An effect instance defines activation, cleanup, eligible scoped events and any internal state such as charges or cooldowns. Numeric effects use StatsComponent; behavior effects subscribe only to the necessary domain owner or receive explicit callbacks. Event-driven effects need recursion/trigger limits and clear attribution to avoid infinite damage or reward chains. Register effects when acquired, dispose on removal, and reconstruct them from stored IDs and saved state once. Keep stat/effect eligibility testable without rendering.

## 8. Enemy AI and navigation

**Confirmed:** reusable enemy finite state machines and dedicated boss phase controllers. Use common perception, locomotion, health, combat and damage components where applicable. A candidate regular enemy workflow is idle/patrol, investigate/seek, pursue, telegraph, attack, recover, stagger (where supported) and dead. Archetypes choose data-driven tactics and attacks rather than all sharing identical behavior. Perception respects range and line-of-sight as defined; don't require enemies to match player parkour skill. Boss phase controllers own transitions, threshold rules and attack pools independently of ordinary FSM state.

Navigation intent goes through the enemy movement authority; path requests are rate-limited as measured and do not teleport actors across geometry. Separate path planning from local collision avoidance. Use pre-authored navigation meshes per module, transformed with the module scene. Validate walkable seams, navigation layers and compatibility of adjacent regions. Explicit NavigationLink3D-style connections represent purposeful traversals or seams when needed; links require behavior to perform the traversal, not just a pathfinding entry. Wait for the navigation map to synchronize after assembling or changing regions before activating agents. Test every allowed socket pair and path connectivity for required enemy spawns. Invalid paths should recover gracefully without bypassing gates or granting unintended rewards.

Keep mandatory encounter enemy identities registered and bound to a single encounter. A despawn, unreachable agent or freed scene must not silently count as a kill; define recovery behavior for technical failures. Use visual/audio telegraphs and readable attack ranges to support aggressive movement-based play.

## 9. Procedural world generation

### 9.1 Graph-first pipeline

**Confirmed:** generate the logical area graph before placing physical modules. Load one complete area at a time. Use standardized grid-aligned connector sockets and bounded retries with a validated fallback. The graph captures intended gameplay topology and traversal requirements; geometry realizes that topology. Avoid physically scattering rooms and hoping they form a valid run.

```mermaid
flowchart TD
    A[Run seed and area definition] --> B[Build constrained logical graph]
    B --> C[Select role-compatible modules]
    C --> D[Solve grid placement and connectors]
    D --> E[Validate layout, progression and navigation]
    E --> F{Valid plan?}
    F -->|Yes| G[Instantiate full area and synchronize navigation]
    F -->|No| H{Retries remaining?}
    H -->|Yes| B
    H -->|No| I[Use prevalidated area fallback]
    I --> G
    G --> J[Activate player and eligible encounters]
```

1. Select area content/version and derive its layout stream. Construct a connected graph with start and boss, mandatory progression route(s), optional branches, convergence and a guaranteed altar opportunity. Reserve appropriate room roles, gates, rewards, traversal challenges and hidden alternatives.
2. Assign compatible authored room definitions and orientation variants to graph nodes. Place modules by snapping matching connectors on the grid, respecting the reserved footprints, elevation rules and clearance constraints.
3. Validate logical reachability including progression gates, physical/socket compatibility, collision overlap, traversability, boss and altar placement, required encounters, spawn markers, navigation connectivity and unused connector caps. Optional advanced traversal must never be the only path to the boss. A mandatory encounter cannot be placed behind its own locked gate.
4. Instantiate validated modules and local controllers before handing control to the player. Verify actual navigation and critical scene references, wait for synchronization and confirm the player spawn is clear.
5. If validation or placement fails, discard the candidate and retry a bounded number of times with distinct deterministic attempt seeds. Record failure reasons. Retry count and solve budget are provisional tuning values; enforce both termination and a generation-time budget.
6. If retries exhaust, use a known valid area-specific fallback, subject to the same content version and validation. If even fallback validation fails, surface a technical error and abort safely; do not trap the player in an unwinnable room or penalize them for a generation failure. Do not silently change an accepted layout during a run.

The intended topology may contain multiple interconnected routes and loops rather than a simple room corridor. Guarantee gate-aware progression and boss convergence, not merely connectivity of an undirected graph.

### 9.2 Module authoring contract

Each module has a stable ID, role tags, footprint bounds, orientation policy, navigation surfaces and typed markers. Define a canonical local origin, Godot world scale (initial convention: one unit is one meter), grid spacing and allowed rotations. Connector sockets have stable local IDs, an integer grid position, direction, compatible socket type/size, elevation or floor, clearance and any traversal/gate constraints. Connections must agree in world position and face opposite directions. Explicitly reserve height and clearance for players, enemies and opening gates. Use compatible variants for doors, arches, streets, bridges and vertical transitions as content develops.

Module metadata also declares encounter activation zones, eligible enemy spawn points, reward/healing positions, map display geometry, secret discovery triggers and whether specialized traversal is optional. Keep gameplay markers distinct from decorative models. Use capped ends or authored blockers for unused connectors. Validate collision footprints conservatively or with tested compatible overlaps; avoid accidental holes, overlapping navigable rooms and unseen bypasses. The exact grid cell size, socket taxonomy, dimensions and rotation set must be prototyped in Phase 4, not frozen in this document.

### 9.3 Randomness and reproducibility

**Confirmed:** independent seeded streams for layout, encounters, rewards and effects. Derive stable versioned sub-seeds from the root run seed and purpose-qualified IDs instead of consuming a global random stream everywhere. Suggested keys include area ID, layout attempt, room-instance ID, encounter-instance ID, reward source/offer index and effect instance. Sort iteration input by stable IDs where order matters; do not rely on dictionary, filesystem or node iteration order to generate gameplay outcomes.

Use a documented seed-derivation algorithm and separate random-number generator instances; isolate cosmetic randomness. Retrying a layout must not unpredictably change unrelated streams. Conditional encounter activation or an extra cosmetic effect should not perturb future layout or unrelated loot. Save the root seed, generator/content revision, accepted attempt or fallback identity and resolved manifest as needed. For continuing random sequences, preserve stream state or stable event indices; store 64-bit values losslessly, for example as decimal strings.

A seed reproduces supported procedural decisions only with compatible generator rules, engine/RNG behavior and content. It does not guarantee identical floating-point physics, AI simulation, combat or replays between Windows and Linux. Debug reports include seed, area, revision, generation attempts and a concise layout signature. Never log unnecessary personal data.

### 9.4 Loading and area lifetime

A RunController survives area replacement; the currently playable area is fully instantiated, without per-room streaming as the starting approach. Construct only one active gameplay area at a time and instantiate the next area when leaving the safe transition. Clear navigation regions, signals, encounters, projectiles and area-local effects on teardown. Retain only run-level state and effects. If any loading optimization is needed, measure resource loading, module instancing and navigation synchronization separately. Staged or threaded resource loading is a candidate, not an obligation; obey engine scene-thread restrictions.

The sanctuary and safe transitions are authored non-combat scenes. The player retains the appropriate run state across areas but does not carry live scene dependencies on the prior area. Define a loading state during which input and attack/encounter timers are controlled, and never activate enemies before the environment and player are ready.

## 10. Encounters, minimap and reward acquisition

**Confirmed:** use predefined encounter templates; resolve eligible variations when the encounter activates. Each generated encounter instance has a stable ID, template, zone, gates and roster/reward policy. Candidates for variation may depend on area, room tags, progression (where explicitly permitted), and active Last Rites. Baseline area difficulty is fixed rather than dynamically scaled with player performance. Rites may explicitly increase risk in future eligible encounters; do not reroll or retroactively modify completed encounters.

Separate discovery, activation, completion and reward claiming. An illustrative lifecycle is undiscovered → discovered/unvisited → active → completed → reward claimed. Optional encounters can remain unvisited when bypassed. Activation is idempotent: close permitted gates, resolve the eligible roster once, register required spawned identities and begin the encounter. A completion check tracks required objectives, not simply scene child count; release gates on legitimate completion. Mandatory encounters use magical or environment-specific blocking as appropriate. Optional challenges and rooms must not silently become mandatory. If a content or spawn failure would make progression impossible, report and recover safely rather than award duplicate loot or permanently lock a route.

Rewards are issued via a single owner with stable reward-entitlement IDs. A reward source (encounter, destructible, pickup, exploration discovery or challenge) must not re-award its contents after repeated interaction, gate toggling, signal duplication or resume. Validate eligibility, choose from the independent reward stream and commit once. An optional challenge failure records loss of its reward opportunity without additional challenge-imposed penalty.

### 10.1 Map data and presentation

**Confirmed:** discovered-module graph rendered in a 2D UI. Map discovery is owned by the area/map-state service, not by the Control drawing the minimap. Use module graph edges and positions/floor data to draw known rooms, compatible discovered connections, current module and relevant known markers. Do not reveal unexplored hidden rooms, rewards, secret connectors or boss paths prematurely. Handle vertically overlapping rooms with floors or a legible projection. Mark current player module from validated trigger or spatial membership, not just nearest room center. Store the discovered set by instance ID. No secondary 3D overhead camera is required.

## 11. Run progression, economy and Last Rites

### 11.1 Run lifecycle

```mermaid
flowchart TD
    A[Sanctuary] --> B[Create RunState and choose starting loadout]
    B --> C[Generate and play area]
    C --> D{Outcome}
    D -->|Player collapse| E[Terminate attempt and commit permanent progress]
    D -->|Nonfinal boss defeated| F[Safe transition]
    F -->|Continue| C
    F -->|Suspend| G[Validated single-use suspended run]
    G -->|Resume at transition| F
    D -->|Final boss / story resolution| H[Complete attempt and commit outcome]
    E --> A
    H --> A
```

The run owner manages attempt identity, seed, generator/content version, current area, selected loadout, integrity, run modifiers, temporary currency, pending rewards, rite counts and explicit lifecycle state. It owns active, safe-transition, suspending, resumed, terminating and terminal states as appropriate. It is the sole authority for moving between area, transition and end-run flows. Domain events can request transitions but cannot run them independently. End an attempt once, dispose its temporary effects and reconstruct the skeleton at the sanctuary after failure. Ending resolution and postgame unlocks follow GDD requirements; exact ending content remains open.

Permanent profile and run state are independent. Soul Fragments, milestone eligibility, acquired unlocks, discoveries, endings and sanctuary growth are permanent. Kingdom Coin, temporary upgrades and accepted rites remain attempt-specific. Unlocking a weapon by milestone makes it eligible for purchase, not automatically obtained. A central transaction validates funds and ownership and commits currency plus unlock together. Permanent discoveries and milestone rewards are idempotent and should persist at justified transaction boundaries; they must not be repeatedly granted by reload or loss of an active attempt.

Transition controller grants exactly one free choice between healing and an upgrade and allows optional purchases. It owns pending offers, the free choice consumed flag and shop reward/purchase identities. Preserve these through suspend/resume so a player cannot repeatedly claim the free choice or reroll the same shop.

### 11.2 Upgrades and stacking

Upgrades are defined by rarity, eligibility tags, repeatability, stack caps and requirements. Ordinary upgrades are obtained from encounter rewards and environmental loot. Resolve offers through the reward random stream, then validate ownership, compatibility and stack policy with the run progression service. Statistical modifiers use identifiable sources; modular behaviors subscribe to scoped events (see Section 7.4). Unique effects cannot be collected twice unless a specific replacement policy is approved. Stackable effects receive an explicit stack count and formula, not implicit multiple copies of presentation nodes.

Centralize offer filtering and acquisition; the UI never creates effects directly. Persist accepted upgrade IDs, stacks and relevant effect state, then rebuild modifiers from definitions once on resume. Rarity weights, actual caps, item lists, proc balance and exclusions remain gameplay tuning decisions.

### 11.3 Last Rites

Last Rites are an optional bargain system distinct from ordinary rarity tiers. Every area guarantees one altar opportunity and may contain rare hidden alternative altars. A maximum of one accepted rite per area means a normal three-area full run can accept at most three. Rejecting an offer must not consume acceptance; additional altars cannot override the limit. Show both positive and negative effects before confirmation. Once accepted, their effects last for the current attempt unless a rite's defined trigger/conditional behavior says otherwise; no permanent stats by default.

The LastRites service owns per-area acceptance and eligible offer generation, validates availability and compatibility, and atomically installs the reward and penalty plus records the acceptance. If any part fails, do not grant only the benefit or mark acceptance without effects. Effects use the same stat and scoped event contracts as other upgrades, with clearly identifiable rite sources. Encounter modifiers apply only to future eligible activation unless an explicitly communicated real-time effect says otherwise. Previously issued loot and resolved encounters remain valid. Display accepted rites and risk information in the HUD or relevant build screen. Test concurrent/repeated interaction commands, hidden altar alternatives and persistence across areas.

## 12. Persistence and failure recovery

### 12.1 Confirmed save policy

- Versioned JSON files with separate permanent profile and suspended-run data.
- One permanent player profile initially; no profile selection interface required.
- A run may be suspended only at a safe transition location. The sanctuary persists independently.
- Initially, unexpected shutdown or quitting outside a permitted safe transition forfeits the interrupted attempt. Evaluate a carefully bounded crash-recovery policy before release. Do not introduce automatic mid-area checkpoints or claim that strict suspension already provides crash recovery.
- Resumption continues the existing attempt once; terminal runs cannot be restored from previous suspend states.

Proposed local data structure (under Godot's platform-appropriate writable user data directory):

```text
user://
  profiles/
    profile_01/
      profile.json
      suspended_run.json       # only when a valid suspension exists
      backups/
  settings.cfg
  logs/
```

Transient diagnostics and backups are not selectable saves. Keep settings separate from gameplay persistence. Design the path convention to allow extending to more profiles later, but do not implement a multi-profile framework now.

### 12.2 Serialization contract

Both JSON schemas include an integer schema version; store content and generator revision, and game version where relevant. Define explicit field types, required values, defaults and invariants. Use stable IDs rather than resource file paths; look up known content only. Do not deserialize executable objects or scene references from saves. Validate size, types, ranges and cross-field consistency; represent exact 64-bit seed/RNG data without conversion to imprecise JSON numbers. Unknown content IDs or incompatible generator revisions require migration or a clear cannot-resume message, not a silent reroll.

| Permanent profile data | Suspended run data |
|---|---|
| Profile ID, revision, schema version | Attempt ID, schema, content and generator revision |
| Soul Fragments, milestone progress and earned reward IDs | Root seed, resolved layout/attempt or fallback manifest when needed, random state/indices |
| Eligible and purchased weapon IDs, unlocked pools | Completed areas, safe transition identity, next area and pending transition state |
| Sanctuary upgrade/growth flags and discoveries | Active core/secondary IDs plus relevant runtime ammo/charges/cooldowns |
| Ending and postgame flags, run statistics | Integrity, temporary upgrades/stacks, effects with persistent runtime state |
| Permanent transaction ledger / applied IDs as needed | Accepted rite IDs and per-area counts; Kingdom Coin |
| Consumed/terminal attempt records needed to invalidate stale suspend data | Discovered map and encounter/reward flags as needed, pending offers and unique claim IDs |

This table is a logical contract, not a frozen schema for every field. Implement only relevant state for the current phase. If the active area is unloaded at a transition and never revisited, keep its completion summary rather than full live geometry. A safe transition must settle or explicitly serialize pending choices and interactions; active combat/projectile nodes are not saved.

### 12.3 Write reliability and consistency

Write to a temporary file on the same filesystem, validate the complete serialized data and commit by a platform-tested atomic replacement where supported. Retain a previously validated backup and report write failures; do not destroy the last good data when a save fails. Explicitly test interruption and replacement on Windows and Linux. Atomic replacement alone is not proof of power-loss durability; flush where supported and measure recovery behavior. Include versioned migrations as pure data transformations tested against fixture files.

Separate JSON files are not automatically transactional together. Maintain an attempt/transaction ledger or a similarly tested commit protocol in the permanent profile to distinguish valid, consumed and terminal attempt IDs and prevent stale backups from resurrecting runs. Use unique transaction IDs for permanent rewards and unlock/purchase operations; recovery must handle a crash before or after each commit boundary.

A suggested strict-suspension protocol:

1. Enter a permitted transition, settle/record pending rewards, block conflicting requests and capture validated pure data.
2. Commit required permanent transactions and a durable suspension snapshot; record that the attempt/generation is eligible for continuation using a consistent commit protocol. If suspension fails, clearly report it and leave the current playable transition intact when safe.
3. On launch, validate a candidate snapshot, required content, attempt identity and ledger eligibility before offering Continue. Invalid or incompatible data is reported.
4. On Continue, restore into a prepared but inactive safe transition; commit a durable consumed marker before handing control to the player. Old copies are no longer eligible. A failure before consumption should retain a valid suspension. With the initial strict policy, a failure after consumption does not promise restoration.
5. A subsequent permitted suspension creates a new distinguished suspension generation for the same active attempt. On failure or victory commit the terminal outcome and permanent rewards once; invalidate all prior suspension generations for that attempt.

Never automatically roll back a profile ledger in a way that revives a terminal or consumed suspension. A corrupt suspend file cannot grant a fresh attempt's permanent reward or reset Kingdom Coin. Design recovery and backup restoration explicitly with the owner before release. Test forced interruption before and after important writes and reject inconsistent combinations. If persistence cannot guarantee safe continuation, prefer a visible error to silently losing profile data or granting unintended rewards.

## 13. UI, input, settings and audiovisual presentation

**Confirmed:** scene-based Godot Controls with lightweight presenters and signals. Use a CanvasLayer-backed HUD and separate Control scenes for menus, altar offers, map, transition choices, loadout, pause/settings and ending screens. Presenter reads an authoritative snapshot, listens to locally scoped updates, and sends requests to the appropriate owner. The UI may format values and show errors, but cannot directly spend currency, set integrity, accept rites or unlock weapons.

Keep menu input focus, mouse capture, pause state and action contexts coordinated through game flow. Design controls with keyboard/mouse and controller navigation in mind; controller implementation starts after Phase 2. Optional sanctuary training and first-run contextual guidance use profile flags and contextual triggers, not compulsory tutorials every attempt. Track discoverable guidance explicitly. Use a scalable UI, readable telegraphs, subtitles, configurable HUD/crosshair and cues that do not rely solely on color.

### 13.1 Retro rendering

Use a hybrid PS1-inspired low-poly asset direction plus configurable retro post-processing/material effects. Keep the core environment and hit readability functional without dithering, resolution reduction, vertex jitter or other optional retro treatments. Choose implementation of each effect after renderer capability testing. Separate viewmodel presentation from world collision and keep retro effects independent from gameplay timings and camera aiming. Provide adjustable resolution/render scaling, motion effects, FOV, sensitivity and graphics presets as validated. Do not lock a renderer simply because one prototype effect works.

### 13.2 Audio

Original or appropriately licensed music and sound assets only. Music direction is gothic medieval atmosphere with aggressive electronic percussion in combat. Use local spatial emitters for footsteps, weapons, enemies, impacts and environmental sounds; use a scoped encounter-state signal to request music transitions. AudioManager, if used, owns music and global mixer settings, not damage or encounter state. Candidate buses: Master, Music, Combat, Movement, Environment, Dialogue and UI. Independent volume controls and readable visual feedback must support play without relying on audio. Dynamic music layering and extensive dialogue are later content/polish work.

## 14. Performance, renderer and physics benchmarks

**Confirmed:** profile representative scenes and optimize measured bottlenecks. Do not select the production renderer or physics rate in advance. Establish repeatable benchmark scenes and record engine build, platform, CPU/GPU, graphics settings, resolution, tick rate, seed, content revision and test procedure. Use exported/debug and release measurements as appropriate; document differences.

| Gate | Test | Decision evidence |
|---|---|---|
| Renderer | Same representative low-poly level on Compatibility, Mobile and Forward+ with comparable lighting, materials and optional retro effects | Visual parity/limitations, average and p95 frame times, CPU/GPU cost where available, memory and stability |
| Physics | 60 and 120 Hz at comparable render settings | Movement/landing, collision reliability, input feel, CPU time, frame pacing, navigation and melee behavior |
| Area generation | Same set of seeds, varied graph/module density | Success, attempts/fallback rate, solve time, instantiation time, navigation readiness |
| Combat load | Representative simultaneous enemies, projectiles, effects and upgrade combinations | Frame pacing, physics/script hotspots, duplicate or lost hits |
| Area transition | Repeated area changes and runs | Loading latency, increasing memory, stale listeners, node/Resource lifetime |
| Release | Windows and Linux exports on chosen reference devices | Playability, settings/input, reliable persistence, stable performance |

Initial candidate goal from the GDD is 60 FPS at 1080p with scalable resolution on an agreed modest reference system (16.67 ms frame budget). This is a target, not a measured result or the approved minimum hardware spec. Choose low-end and typical reference machines, define repeatable warm-up/capture duration and allowable p95/slow-frame thresholds before approving the production renderer. Record missing GPU metrics when unavailable rather than fabricate equivalence. Renderers may differ in lighting/effect availability; make comparisons at achievable visual quality and note failures instead of pretending exact parity. Keep renderer and physics variables separate where practical.

Optimize based on evidence: mesh/material batching, collision complexity, navigation query cadence, shader cost, visibility, resource reuse, spawn/instantiation hotspots or pooling only where demonstrated. Profile on actual target hardware; the developer machine alone is not proof of acceptable minimum performance. Save benchmark records under `docs/decisions/` or a documented equivalent. Revisit relevant benchmarks when major content or engine changes occur.

## 15. Testing and validation

**Confirmed:** combine automated tests with dedicated manual testing sandboxes. Evaluate GUT and GdUnit4 against the pinned engine and both targets before adopting one. Compare typed GDScript usability, headless execution, assertions/fixtures, reporting, maintenance, dependency/installation cost and licensing. Select one by documented decision; do not assume compatibility or install both as permanent dependencies. A minimal native headless harness can validate core setup and basic tests before selection.

| Suite | Representative coverage |
|---|---|
| Unit/data validation | Stat order and removal; stacks/unique effects; currency transactions; rite cap/atomicity; seed derivation and independent streams; definition IDs; state-transition and cancellation guards |
| Movement integration | Hop buffering and landing; slope and step behavior; traversal reset; layer arbitration; one movement owner; comparable outcomes under timestep changes |
| Combat integration | Active windows and sweep coverage; occlusion; dedup/multi-hit policy; defense; ranged obstruction; secondary cancellation; terminal collapse once |
| World generation | Many fixed and varied seeds; graph reachability under gates; compatible sockets; no overlaps; guaranteed altar and valid boss; navigation; retry/fallback termination |
| Encounters and rewards | Eligibility resolved once at activation; gate/roster correctness; optional bypass; once-only loot; challenge failure; effects correctly disposed |
| Persistence | Round-trip JSON; corruption/unsupported IDs; exact seed values; migrations; free-choice and reward idempotency; strict resume consumption; terminal invalidation; interruption boundaries |
| Run orchestration | Full start → encounter → transition → resume → failure/victory; permanent data retained; temporary effects discarded; no stale area references |
| UI and exports | Input focus, map discovery, settings, controller after Phase 2, Windows/Linux startup and save smoke tests |

Use deterministic fixture inputs for rules; avoid asserting bit-identical simulated movement across different machines. Fix and log random seeds in regression tests, and retain a failing seed/layout signature for investigation. A candidate generation gate is a headless batch of at least 100 seeds during development, expanded after content grows; set final seed counts, runtime budgets and acceptable fallback rate through validation. Inject failure cases, including invalid content and unavailable connector placement, to exercise bounded handling. Check required navigation behavior in a physics/scene integration test as well as data-only graph tests.

Create manually playable scenes/runners for movement, combat, enemy attacks/AI paths, generation and map, upgrades/rites, safe transition/persistence and performance. Each sandbox has clear start instructions, debug controls and reset capability; developer cheats must be absent or explicitly disabled in production exports. Headless tests cannot establish fun, input feel, attack readability, motion comfort or visual fidelity. Owner playtesting is required at applicable gates. Record reproduction steps, expected results and limitations; do not report unexecuted tests as passing.

## 16. Source control, CI and Codex workflow

**Confirmed:** feature branches with manual review before merging; headless project validation and tests for feature-branch pull requests. Use Git/GitHub with a protected stable branch where practical. Phase 0 establishes a reproducible editor/import/run workflow and automated PR checks. Record the exact Godot engine version and export templates; pin CI tool/dependency versions deliberately. Configure a workflow that imports the project headlessly, validates project/script loading and content, executes the adopted test runner (or initial native harness), and returns failure on test/import errors. Do not rely on a zero exit code if the runner fails to execute tests; report test counts and failures. Run export smoke builds on Windows/Linux at relevant milestones, not necessarily every commit.

Track source scenes, scripts, project settings, authored Resources, original assets, needed import configuration and persistent Godot UID sidecars. Ignore generated `.godot/` cache, local runtime saves/logs, local editor state where appropriate, exported builds and secrets. Use Git LFS only for large binary assets when warranted and document required setup. Keep credentials out of the repository. Use reproducible asset naming, licensed source records and consistent scale/pivots; GLB/glTF is the working interchange format subject to import tests.

For every Codex implementation task:
1. Read the GDD, architecture, applicable roadmap phase and repository instructions. Check existing code and tests before proposing changes.
2. Work on a bounded feature branch. Implement only the requested scope with reusable components and tests appropriate to that phase.
3. Validate through the available pinned Godot setup and manual sandbox instructions. Report actual commands/results, unrun tests, known issues and design deviations.
4. Submit a reviewable diff and specific acceptance checklist. Do not merge without manual owner review or continue into the next major milestone without approval.

If implementation reveals a significant architectural conflict, record a proposed decision change (context, alternatives, rationale, impact, migration and validation), get approval and update living documentation. Do not rewrite core systems without a measured reason. Avoid speculative systems, unused placeholders masquerading as features, and installing unapproved dependencies.

## 17. Implementation sequence and acceptance gates

Detailed tasks belong in the development roadmap; this table connects the technical dependencies to GDD phases.

| Phase | Technical scope | Key acceptance gate |
|---|---|---|
| 0 — Foundation | Pin engine/Jolt, typed project conventions, repo/CI baseline, test framework evaluation, docs | Reproducible project import/run, headless validation, documented decisions |
| 1 — Movement | Input, CharacterBody3D movement, camera, state layers, obstacle sandbox; tick-rate comparison | Owner approves movement; 60/120 Hz data and deliberate tick choice |
| 2 — Combat | Longsword, attack timeline, sweeps/projectile approach, damage, stats, defense, initial secondary | Combat/parkour integration, reliable hits and cancellation; begin controller work afterward |
| 3 — Enemies | Shared FSM, boss phase interface, navigation behavior, arena sandbox | Readable AI, stable movement/pathing and encounter-ready actors |
| 4 — Procedural world | Graph, grid sockets, room authoring, navigation seams, seeded streams, fallback, encounter activation/map | Valid routes and reproducible manifests, tested retry/fallback, representative renderer benchmark/selection before production art |
| 5 — Run progression | RunController, encounter rewards, upgrades/effects, Last Rites, currencies and transition choices | One-time rewards, statistical stacking/cleanup, per-area limits, full basic run lifecycle |
| 6 — Sanctuary/persistence | Profile, milestones and purchase, loadout, safe transition JSON suspension, strict shutdown | Round-trip and failure tests; no duplicated currency, consumed or terminal run restoration |
| 7 — Graveyard vertical slice | Integrate boss, authored modules, both secondaries, representative loot/rites, retro visuals, original/licensed audio and settings | Repeatable first-area loop, clear tutorial and progression, tested generation/persistence and measured performance |
| 8 — Town | Extend module/enemy/content pools and second area | New area reuses contracts; safe transition preserves build and progression |
| 9 — Castle/story | Third area, boss, resolution and ending identity | Full three-area attempt and terminal progression validated |
| 10 — Release polish | New optional content, final controller/accessibility, profiling, balance, cross-platform exports and crash-recovery decision | Owner-approved playability, reliability, performance and release scope |

The camera/movement sandbox, combat prototype and graveyard slice are independent acceptance milestones. Plan early renderer comparison with a representative scene; a fuller generated-area benchmark may refine it before committing production asset work. Only expand content after proving the loop. The initial slice's approximate 6–10 modules, three standard enemy types, one boss, ten upgrades and 3–5 rites are working content targets, not a requirement to implement them immediately. Controller support begins after the initial combat prototype, not only during polish.

## 18. Risk register and deferred decisions

| Risk / decision | Mitigation and closure |
|---|---|
| Physics rate or movement tuning unsuitable | Benchmark ticks and validate feel before combat scale-up; record chosen rate and config |
| Renderer effect support/performance uneven | Test all three renderers; select using representative scene evidence; keep retro effects optional |
| Module placement creates unwinnable routes | Graph and physical validation, gate-aware checks, bounded retries and prevalidated fallback |
| Navigation seams fail after rotation/placement | Author consistent sockets/nav regions, explicit links with traversal behavior, test paired modules and synchronization |
| Shared Resources mutate across instances | Definition/runtime separation, registry validation, repeated-instance regression tests |
| Hit windows skip or duplicate damage at high speed | Physics-timed sampled sweeps, attack instance target dedup, tick-rate regression tests |
| Event-driven modifiers grow into tangled callbacks | Scoped communication, explicit authority, typed outcomes, source IDs, lifecycle cleanup and bounded procs |
| A rite or upgrade can be accepted twice | Central eligibility/stacking, transactional acquisition, repeat-input and resume tests |
| Save interruption duplicates or loses rewards | Versioned validation, reliable replacement, idempotent transactions and consumed/terminal ledger |
| Strict suspension frustrates players after crashes | Disclose policy in-game; evaluate bounded crash recovery before release without resurrecting terminal runs |
| Framework/version mismatch or fragile CI | Verify pinned engine/export versions and runner compatibility; fail on import/test errors |
| Content/performance scope expands too early | Establish sandbox and slice gates; profile actual targets, defer unnecessary frameworks and content |

Still open: final renderer and tick rate; exact minimum/reference hardware and performance thresholds; test framework selection; detailed module/socket dimensions; generation budgets and seed derivation implementation; collision layer table; detailed save schema/migrations and recovery protocol; final balance values, control mappings and full content definitions. The proposed directory and class names, formulas and schemas are working contracts rather than owner-confirmed final APIs. Reassess the crash-recovery rule before release. No benchmark result, engine install, CI workflow or test implementation is claimed in this document.

## 19. Decision traceability — owner-approved baseline

### Workshop 1 — foundations

- Pin Godot 4.8-stable; upgrade deliberately.
- Typed GDScript.
- Benchmark all three renderers before selecting the production renderer.
- Jolt Physics.
- Component-based scene architecture with limited inheritance.
- Custom Godot Resources with separate runtime state.
- Automated tests alongside dedicated manual testing sandboxes.
- Feature branches with manual review before merging.

### Workshop 2 — gameplay architecture

- Benchmark 60 Hz and 120 Hz during the movement prototype.
- Layered movement, traversal, combat and condition states.
- Gameplay-timed melee sweeps/volumes plus ranged projectiles.
- Data-driven attack timing synchronized with animations.
- Quick-use secondary attacks with controlled cancellation windows.
- Reusable enemy finite state machines and dedicated boss phase controllers.
- Centralized stat calculation with identifiable modifier sources.
- Explicit method calls and locally scoped signals.

### Workshop 3 — procedural generation and run architecture

- Graph-first generation followed by physical module placement.
- Standardized grid-aligned connector sockets.
- Load one complete area at a time.
- Bounded retries followed by a validated fallback layout.
- Independent seeded streams for layouts, encounters, rewards and effects.
- Pre-authored module navigation meshes with validated connections and explicit links.
- Predefined encounter templates; eligible variations resolved upon activation.
- Centralized statistical modifiers and modular event-driven upgrade effects.

### Workshop 4 — persistence, UI and development quality

- Versioned JSON files with separate permanent and suspended-run data.
- Implement strict suspension initially; evaluate crash recovery before release.
- One permanent player profile initially.
- Scene-based Godot Controls with lightweight presenters and signals.
- Discovered-module graph rendered in a 2D UI.
- Evaluate GUT and GdUnit4 compatibility before adopting one.
- Headless project validation and tests for feature-branch pull requests.
- Profile representative scenes and optimize measured bottlenecks.

All four workshops specified no additional requirements.

## 20. References and change control

### Project documents

- `docs/GAME_DESIGN.md` — gameplay design authority (v1.0).
- `docs/TECHNICAL_ARCHITECTURE.md` — this engineering baseline (v1.0).
- `docs/DEVELOPMENT_ROADMAP.md` — planned phased implementation guide; not delivered by this document.
- `AGENTS.md` — planned repository operating instructions for Codex.
- `docs/decisions/` — proposed architecture decision and benchmark records.

### Godot reference starting points

Use documentation matching the pinned Godot version for implementation and verify actual API and plugin compatibility in Phase 0.

- [Godot 4.8-stable archive](https://godotengine.org/download/archive/4.8-stable/)
- [Rendering methods](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html)
- [Jolt Physics](https://docs.godotengine.org/en/4.8/tutorials/physics/using_jolt_physics.html)
- [Resources](https://docs.godotengine.org/en/stable/tutorials/scripting/resources.html)
- [Autoloads versus regular nodes](https://docs.godotengine.org/en/stable/tutorials/best_practices/autoloads_versus_regular_nodes.html)
- [CharacterBody3D](https://docs.godotengine.org/en/4.8/classes/class_characterbody3d.html)
- [Physics interpolation](https://docs.godotengine.org/en/4.8/tutorials/physics/interpolation/physics_interpolation_introduction.html)
- [Connecting navigation meshes](https://docs.godotengine.org/en/4.8/tutorials/navigation/navigation_connecting_navmesh.html)
- [Using NavigationAgents](https://docs.godotengine.org/en/4.8/tutorials/navigation/navigation_using_navigationagents.html)
- [RandomNumberGenerator](https://docs.godotengine.org/en/4.8/classes/class_randomnumbergenerator.html)
- [Saving games](https://docs.godotengine.org/en/4.8/tutorials/io/saving_games.html)
- [Data paths](https://docs.godotengine.org/en/4.8/tutorials/io/data_paths.html)
- [InputMap](https://docs.godotengine.org/en/4.8/classes/class_inputmap.html)
- [Godot profiler](https://docs.godotengine.org/en/4.8/tutorials/scripting/debug/the_profiler.html)

### Revision history

| Version | Date | Description |
|---|---|---|
| 1.0 | December 29, 2026 | Consolidated four owner-approved technical workshops; established initial architectural contracts and validation gates aligned with GDD v1.0. |

Future approved changes should specify the previous decision, reason, replacement, affected systems, compatibility/migration impact and test plan. Preserve owner-selected design intent and explicitly record benchmark outcomes. This document is the architecture baseline, not the implementation itself.
