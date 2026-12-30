# The Necromancer’s Summon

## Development Roadmap

**Version:** 1.0  
**Date:** December 29, 2026  
**Status:** Proposed implementation plan — awaiting owner review; no tasks presumed complete  
**Companions:** `GAME_DESIGN.md` v1.0 and `TECHNICAL_ARCHITECTURE.md` v1.0  
**Engine:** Godot 4.8-stable · Typed GDScript · Jolt Physics  
**Platforms:** Windows and Linux

---

## 1. Purpose and operating rules

This roadmap translates the approved Game Design Document (GDD) and Technical Architecture Document (TAD) into independently reviewable implementation tasks for Codex. It describes work to be done, not work already completed. The GDD governs gameplay intent, the TAD governs engineering decisions, and this roadmap governs sequence, scope and acceptance. All proposed content counts, names, numerical balance values, task subdivisions and benchmark thresholds remain provisional unless confirmed in those documents or explicitly approved thereafter.

The development strategy is to **prove movement first, prove combat second, prove a complete roguelite loop third, then expand content**. Do not build the entire game in one Codex prompt. Implement one task at a time, or combine only tightly coupled tasks with the owner's approval, and review results before advancing. Do not assume the existence of a Godot scene, script, plugin, CI pipeline or installed dependency simply because it is described in these documents.

### 1.1 Task identifiers and status

Tasks use stable identifiers such as `1C` (Phase 1, Task C). Each task defines its dependency, implementation scope, deliverable and verification requirements. Dependencies refer to accepted tasks, not merely branches that contain unfinished work. The owner may approve a parallel task on a separate worktree if its dependencies and interfaces are stable. Otherwise follow the listed order.

Each unchecked task below starts as **planned**. After implementing it, record its status, branch/PR, test evidence, open limitations and owner approval in the repository's task tracking system (or a simple development log). Do not mark a task accepted just because code was generated. Status choices: Planned → In progress → Ready for review → Accepted; Blocked when a dependency or decision prevents progress. A prior task can be reopened for an evidenced defect.

A **phase gate** is a human-reviewed checkpoint; later phases are not automatically authorized by completing an earlier phase. Automated tests can prove correctness, but not whether movement feels enjoyable, combat reads well, or the narrative lands. The owner makes those decisions through playtesting.

### 1.2 Non-negotiable constraints

- Pin Godot 4.8-stable; upgrade only deliberately. Typed GDScript, Jolt, component-based scenes, limited inheritance, custom Resource definitions separated from runtime state.
- Benchmark Compatibility, Mobile and Forward+ before choosing production renderer; benchmark 60 Hz and 120 Hz during the movement prototype. Record findings; do not preselect either benchmark result.
- Momentum-heavy movement, held-jump auto-hopping, skill-based strafing, fast aggressive combat, movement defense with weapon-specific blocking/parrying, one core and one quick-use secondary weapon.
- Three sequential, graph-first generated areas with authored grid-aligned modules, interconnected routes, required/optional encounters, validated fallback, independent seeded streams, pre-authored navigation and explicit validated connections.
- Last Rites: one guaranteed altar per area, rare hidden alternatives, no more than one accepted rite per area; benefits and penalties disclosed and committed together. Temporary ordinary upgrades have rarity, stack/unique rules and event-driven/stat effects.
- Keep Soul Fragments permanent and Kingdom Coin run-only. Milestone eligibility precedes weapon purchase. Safe transitions provide one free heal-or-upgrade choice and optional purchases.
- Save/suspend only at safe transitions, versioned JSON and one profile, initially strict suspension with crash recovery reconsidered before release. No stale or consumed checkpoint restores.
- UI uses Godot Controls and lightweight presenters; map is a discovered-module graph. Controller implementation begins after initial combat prototype, not at the very end.
- Use automated tests and manual sandboxes. Evaluate GUT/GdUnit4 compatibility first. CI validates imports/tests on feature-branch PRs. Profile actual bottlenecks.
- Preserve original creative identity, use original or licensed assets; no unapproved expansion or copying specific existing games.

### 1.3 Codex task workflow

1. In the local repository, check status and the current approved baseline; read the GDD, TAD, this roadmap and applicable `AGENTS.md`. Identify the task ID and dependency status.
2. Create a feature branch from the reviewed baseline (example: `feature/phase-1c-bunny-hop`). Use an isolated worktree if desired; do not overwrite the owner's uncommitted changes. If the dependency is missing, report it before extending scope.
3. Inspect existing scenes/scripts and reuse them. Implement only the requested task; add minimal content fixtures, tests, sandbox controls and documentation needed for it. Keep approved contracts intact.
4. Run the pinned engine's headless import and the project's actual test command. Run relevant integration checks when available; provide manual playtest steps for visual and feel-dependent work. Inspect engine errors and test counts, not merely exit status; do not claim unrun checks passed.
5. Produce a reviewable diff, precise summary, actual test results, known limitations and a manual acceptance checklist. Open a PR or deliver a branch for review when requested; never merge automatically.
6. The owner playtests and accepts the task or requests revisions. After the whole phase, review its gate, record unresolved decisions or defects, then authorize the next phase.

**Suggested commands** once the project exists and the correct Godot editor executable is on PATH (use the console executable or configured absolute path on Windows if needed):

```bash
godot --version
godot --headless --path . --import
```

The test runner invocation must be documented after Task 0C. Do not assume a plugin is installed. Keep commands portable or provide separate Windows/Linux wrappers only when useful. An import is a smoke check, not a substitute for unit and integration tests.

### 1.4 Definition of done (all tasks)

- Scope and dependencies are satisfied; no unrelated architectural rewrite or premature future-system implementation.
- Typed scripts, explicit ownership and durable content IDs follow the TAD. Resource definitions are not mutated as runtime state.
- Relevant automated tests include success and failure paths and execute successfully, or their absence is clearly reported as a blocker/limitation.
- The project opens, the affected sandbox/scene runs where applicable, and no known blocking regressions remain.
- No generated caches, credentials, player saves or development-only cheats accidentally enter release content; source assets and persistent UID sidecars are tracked correctly.
- The diff is reviewed; completion and exceptions are recorded; the owner approves before merge or dependent work. Human review is never replaced by a task checkbox.

## 2. Roadmap at a glance

| Phase | Scope | Primary deliverable | Gate |
|---|---|---|---|
| 0 | Foundation | Reproducible Godot project and development pipeline | G0 — workspace and CI |
| 1 | Movement | Graybox movement course | G1 — movement approved |
| 2 | Combat | Longsword/secondary combat sandbox | G2 — combat approved |
| 3 | Enemy framework and controller | Reusable AI, representative enemies, input parity | G3 — encounter-ready actors |
| 4 | Procedural world | Validated generated area, map and encounter zones | G4 — generation and renderer evidence |
| 5 | Run progression | Upgrades, Last Rites, economy, transition loop | G5 — in-memory roguelite loop |
| 6 | Sanctuary and persistence | Permanent progression, loadouts, save/resume | G6 — reliable lifecycle |
| 7 | Graveyard vertical slice | First complete playable area | G7 — approve expansion |
| 8 | Town expansion | First two areas linked | G8 — second area validated |
| 9 | Castle and story | Complete three-area run and initial ending choices | G9 — feature-complete baseline |
| 10 | Polish and release | Release candidate, optional replay content | G10 — release approval |

```mermaid
flowchart TD
    A[0 Foundation] --> B[1 Movement sandbox]
    B --> C[2 Combat sandbox]
    C --> D[3 Enemies and controller]
    D --> E[4 Procedural world]
    E --> F[5 Run progression]
    F --> G[6 Sanctuary and persistence]
    G --> H[7 Graveyard vertical slice]
    H --> I{Owner approves the slice?}
    I -->|Revise| H
    I -->|Yes| J[8 Town expansion]
    J --> K[9 Castle and story]
    K --> L[10 Polish and release]
```

### 2.1 Milestone targets (not delivery dates)

| Milestone | What a player can do |
|---|---|
| M0 — Development-ready (Phase 0) | Launch an empty but valid project; run a repeatable development check. |
| M1 — Movement proof (Phase 1) | Traverse an obstacle course, learn auto-hop and build speed through skill. |
| M2 — Combat proof (Phase 2) | Use the starting longsword and a secondary, evade and parry attacks, recover integrity, collapse and reset in a sandbox. |
| M3 — Roguelite systems proof (Phase 6) | Start and terminate a short procedural test run, collect upgrades, bargain at an altar, suspend at a transition and retain permanent profile progress. |
| M4 — Graveyard slice (Phase 7) | Complete or fail a coherent, randomized first-area experience; roughly 8–12 minutes as a target. |
| M5 — Full-run alpha (Phase 9) | Complete graveyard, town and castle, rescue the necromancer and select an outcome; 30–45 minutes is the successful full-run target. |
| M6 — Release candidate (Phase 10) | Play a tested packaged build on Windows/Linux with finalized controls, reliability, performance and approved release content. |

There is deliberately no calendar estimate. The first three milestones establish actual development velocity and risk; estimate subsequent dates after that evidence. Revisit content budgets when the vertical slice passes, not while building initial mechanics.

## 3. Phase 0 — Project foundation

**Objective:** make the existing workspace repeatable, testable and easy for Codex and the owner to operate.  
**Prerequisite:** user has the local repository and approved design documents. Verify actual paths and current Git state before changing anything.  
**Out of scope:** movement, camera/gameplay systems, combat, enemy AI, procedural generation, progression, final art.

### 0A — Workspace and engine preflight

- [ ] **Dependencies:** None (requires local repository and owner-provided setup).
- **Implement:** inspect Git root, existing `project.godot`, docs and instructions. If no Godot project exists, initialize one at the repo root without overwriting docs. Verify exact engine 4.8-stable, available templates, standard edition and Jolt setting; record current renderer as provisional. Add/verify generated cache exclusions, LF metadata and appropriate UID tracking. Keep user-specific engine paths out of source.
- **Deliverable:** launchable minimal project, version/setup record and README preflight commands.
- **Accept:** pinned engine version verified or blocker reported; headless import succeeds on available environment; Godot opens correct project root; no unrelated files changed.

### 0B — Repository rules and minimal startup scene

- [ ] **Dependencies:** 0A.
- **Implement:** verify root `AGENTS.md` reflects owner-approved instructions; if absent, prepare a concise draft for approval rather than inventing new architecture rules. Agree naming, branch, scene/test conventions and placement of the docs. Create a minimal main scene with a harmless startup/smoke behavior and establish only directories actually used. Set up a documented test/sandbox entry convention.
- **Deliverable:** bootable main scene and repository operating instructions; no speculative managers or components.
- **Accept:** project runs from editor/CLI, startup can be quit cleanly, documentation is discoverable; owner has approved repository rules before gameplay work.

### 0C — Test runner evaluation and initial checks

- [ ] **Dependencies:** 0A, 0B.
- **Implement:** evaluate GUT and GdUnit4 against the pinned Godot version: compatibility, typed GDScript, headless execution, assertions, fixtures, report and licensing. Use a small representative passing/failing test and scene instantiation. Record evidence and choose one with owner approval, or use a minimal native harness if neither is validated. Document exact version/command; avoid retaining both frameworks as dependencies.
- **Deliverable:** decision record, initial smoke/unit tests and executable headless test command.
- **Accept:** real tests run with nonzero count, deliberate failure reports and fails correctly, clean pass succeeds; limitations on untested platforms explicit.

### 0D — Feature-branch CI and validation scripts

- [ ] **Dependencies:** 0C.
- **Implement:** GitHub PR workflow using pinned engine and dependencies; headless import, smoke validation and actual tests. Add error/test-count handling so zero tests or failed imports cannot silently pass; document comparable local commands. Use normal read permissions, no unnecessary secrets. Configure branch protections only with owner approval.
- **Deliverable:** workflow plus local repeatable check instructions.
- **Accept:** local checks pass; demonstrate success/failure in PR CI when remote execution is available. If access prevents CI execution, mark pending; never claim a green check without evidence.

### 0E — Baseline and development readiness review

- [ ] **Dependencies:** 0A–0D.
- **Implement:** verify clean checkout setup, project/editor run, test commands, engine and dependency pins, docs and ignore files. Confirm Windows/Linux setup instructions and identify missing targets or tools. Prepare benchmark record template and candidate reference hardware list (no renderer/physics decision yet). Record any provisional default settings.
- **Deliverable:** foundation acceptance checklist and reviewed baseline.
- **Accept:** owner can open the project, run checks and review PR changes; remaining setup blockers are resolved or explicitly accepted with follow-up dates.

**Gate G0:** Approve project startup, documented commands, test runner decision, branch workflow and actual import/test evidence. Resolve inaccessible engine or CI before depending on those capabilities.

## 4. Phase 1 — Movement prototype

**Objective:** make traversal fun without combat, with a skill ceiling and stable physical behavior.  
**Prerequisite:** G0.  
**Out of scope:** damage, weapon animations, enemy AI, procedural maps, permanent progression, production art/audio.

### 1A — First-person camera, input and graybox test scene

- [ ] **Dependencies:** G0.
- **Implement:** CharacterBody3D with capsule/camera pivot, semantic InputMap actions for move/look/jump/sprint/slide/dash; normalized intent and action-edge handling, mouse capture/menu context, sensitivity/FOV tuning. Build graybox flat course with spawn/reset and camera comfort defaults. Keep controller-agnostic input boundaries without implementing gamepad yet.
- **Deliverable:** runnable movement sandbox with basic walk/look and reset.
- **Accept:** no stale inputs after pause/focus, digital diagonal input normalized, camera and collision independent, direct velocity writer identifiable; owner verifies mouse feel.

### 1B — Ground acceleration, friction, sprint and locomotion state

- [ ] **Dependencies:** 1A.
- **Implement:** typed movement config and one authoritative fixed-step movement controller, acceleration/deceleration, friction, sprint and grounded/airborne transitions. Define layer arbitration foundation; submit impulses instead of other components writing velocity. Add slopes, corners and stair tests; debug speed and grounded indicators.
- **Deliverable:** tuned-in-data ground movement and expanded test course.
- **Accept:** acceleration behaves consistently across render rates, collision and grounded transitions stable, sprint usable without generic stamina, repeatable start/stop tests; test movement state transitions.

### 1C — Jump, held auto-hop and air strafing

- [ ] **Dependencies:** 1B.
- **Implement:** gravity/jump, eligible press buffer, hold-jump landing behavior, momentum preservation and skillful directional air acceleration; expose tuning and optional speed bound for testing. Add jump gaps, timed route and input/speed telemetry.
- **Deliverable:** fully playable movement mastery loop in the sandbox.
- **Accept:** holding jump hops automatically when valid, releasing ends automatic hopping, timing/strafe can improve performance, no unlimited unplanned acceleration or duplicated press per tick; test airborne/landing transitions at varied FPS.

### 1D — Slide and dash

- [ ] **Dependencies:** 1C.
- **Implement:** slide posture/clearance and momentum rules; short directional dash using configurable charges/cooldown candidate; collisions, recovery and explicit arbitration with current states. Avoid inventing universal stamina or implicit invulnerability. Add low-ceiling and blocked-path fixtures.
- **Deliverable:** traversal controller with slide/dash and visual/debug state.
- **Accept:** slide respects ceilings before standing, dash does not tunnel through walls, charge/recovery follows rules, input combinations don't multiply velocity, state resets correctly.

### 1E — Wall jump, ledge traversal and optional challenge

- [ ] **Dependencies:** 1D.
- **Implement:** wall-jump behavior with validated surface/contact rules and momentum interaction; prototype mantling where appropriate per GDD, documenting unresolved feel/scope. Build optional short challenge with a reward entitlement placeholder, accessible bypass and safe return on failure. No permanent rewards or mandatory advanced parkour.
- **Deliverable:** advanced obstacle route with independent novice route.
- **Accept:** repeated wall/ledge interactions recover predictably, no wall exploit or clipping, failed challenge forfeits opportunity without additional punishment/damage; regular path completable without advanced techniques.

### 1F — Camera comfort and movement regression suite

- [ ] **Dependencies:** 1E.
- **Implement:** configurable camera bob/shake/speed effects, input latency checks, interpolation strategy, debug overlay for speed/layers/cooldowns. Expand course for stairs, seams, slopes, moving at speed, corners and repeated reset. Add automated regression tests for layer conflicts, jumps and collision/recovery.
- **Deliverable:** comprehensive graybox movement course and playtest checklist.
- **Accept:** movement remains visually readable with effects disabled, no obvious jitter or unintended drift at tested render rates; resets leave clean state; owner can run each mechanic independently.

### 1G — Physics benchmark and movement approval

- [ ] **Dependencies:** 1F.
- **Implement:** controlled 60-versus-120 Hz tests using identical hardware/config/routes, record responsiveness, collision/hop behavior, CPU/frame time and repeatability. Retune time-unit parameters if needed; record chosen physics rate only after review. Include an initial comparable rendering benchmark scene plan and provisional renderer constraints.
- **Deliverable:** physics benchmark record, preferred tick-rate recommendation and movement tuning Resource snapshot.
- **Accept:** results include both tick rates or a clearly unresolved blocker, documented tradeoffs and owner approval; novice and skilled routes are enjoyable. Do not proceed solely on numerical test results.

**Gate G1 — Movement approval:** owner runs 5–10 minutes in the course, tests auto-hop, sprint, slide, dash, wall jump/ledge behavior where supported, recovery and optional challenge. Record chosen tick rate, comfort controls, known non-blocking limitations and accepted feel. Advanced challenges remain optional.

## 5. Phase 2 — Combat prototype

**Objective:** combine responsive movement and fast, readable weapon combat in a controlled arena.  
**Prerequisite:** G1.  
**Out of scope:** enemy roster and complex AI, full upgrade economy, production weapon art, multi-area runs, permanent save and new core weapon roster.

### 2A — Combat data, health, stats and collision foundations

- [ ] **Dependencies:** G1.
- **Implement:** typed attack/weapon definitions and per-instance runtime state; health/integrity owner and centralized stat/modifier calculation with source identity. Document collision masks for world/actors/hurtboxes/hit queries/projectiles. Implement typed damage request/result resolver, clamps, collapse and local notifications; minimal target dummy and sandbox reset.
- **Deliverable:** reusable combat rules with health/stats test fixtures.
- **Accept:** damage applies once through authority; no shared Resource mutation; stat modifier removal and health clamp tests, repeated collapse emits once; dummy can be damaged/healed.

### 2B — Longsword attack timeline and melee sweeps

- [ ] **Dependencies:** 2A.
- **Implement:** first-person placeholder longsword, data-driven wind-up/active/recovery timeline synchronized to viewmodel animation; sweep or multiple sampled volumes, world occlusion, per-target/per-instance dedup and explicit multi-hit policy. Primary attack chaining only where defined; feedback based on resolved hits. Use movement intent for attack impulses rather than changing velocity from combat.
- **Deliverable:** playable first core weapon with hit/debug display.
- **Accept:** hit versus miss readable; no through-wall strikes or hurtbox duplicates, active window cannot be skipped at chosen tick, resource definitions unchanged; hit timeline tests at both benchmark frequencies where relevant.

### 2C — Longsword special, parry and action arbitration

- [ ] **Dependencies:** 2B.
- **Implement:** candidate lunging/special attack and timed longsword-specific parry with explicit defense state/windows. Establish combat/traversal/condition priority and cancel rules; connect a controlled incoming-attack fixture, hit reactions and movement requests. No universal block or parry.
- **Deliverable:** longsword offense/defense sandbox.
- **Accept:** correctly timed defense resolves expected outcome, late/early defense behaves predictably, incoming hits and collapse interrupt appropriately; dash/slide/attack overlap cannot bypass cancellation restrictions.

### 2D — Secondary slot and hand crossbow projectile

- [ ] **Dependencies:** 2C.
- **Implement:** quick-use secondary action separate from core; equip runtime, charge/ammo/cooldown policy as explicit provisional data. Hand crossbow projectile with swept collision, obstruction, lifespan and feedback; return to core action state and enforce cancellation windows. No mandatory long swap animation.
- **Deliverable:** one functional selected secondary and projectile tests.
- **Accept:** quick-use remains distinct from primary, no overlapping forbidden actions or unlimited cancel loops; projectiles cannot pass through intended solid blockers or hit twice.

### 2E — Throwing daggers and secondary replacement validation

- [ ] **Dependencies:** 2D.
- **Implement:** second initial secondary (throwing daggers) using the same contracts, with a distinct quick-use identity; sandbox method to choose/replace secondary, discard stale runtime/listeners and preserve valid equipped core. Validate data-driven eligibility and no extra slots.
- **Deliverable:** both starting secondaries available for testing (early implementation to support later slice).
- **Accept:** switching affects only secondary, each has distinct feel/data, old projectile/charges/callbacks do not leak into new equipment; both share cancellation and collision rules.

### 2F — Combat healing, feedback and multi-target arena

- [ ] **Dependencies:** 2E.
- **Implement:** test combat-based recovery and environmental healing pickups, integrity HUD, collapse/reset flow, readable impact/parry warnings, simple original placeholder feedback. Add mixed target fixtures and repeatable damage/attack scenarios. Recovery quantities/drop policy provisional; no passive regen mandate.
- **Deliverable:** standalone combat sandbox with target pressure and healing.
- **Accept:** both recovery sources function only through health authority; no overheal/duplicate pickup; movement and attacks cooperate through layered states; HUD tracks authoritative values.

### 2G — Combat playtest and regression gate

- [ ] **Dependencies:** 2F.
- **Implement:** run tests for timing, sweep trajectory, projectile collision, defense, stats, action cancellation, recovery and collapse. Instrument attack timeline and hit outcomes. Tune longsword/secondaries in Resources based on owner playtest, not arbitrary expanding movesets.
- **Deliverable:** documented weapons/control reference, combat regression report and accepted prototype.
- **Accept:** owner can attack, move, evade, parry and use secondaries without frustration; no known blocking hit or cancellation bugs. Fixtures may replace full enemies until Phase 3.

**Gate G2 — Combat approval:** core feel, hit readability and weapon-specific defense accepted. After this gate begin controller support in Task 3A; do not defer basic controller implementation until release.

## 6. Phase 3 — Enemy framework and controller

**Objective:** reusable enemy actors and distinct combat pressures without procedural complexity; begin actual controller implementation after G2.  
**Prerequisite:** G2.  
**Out of scope:** full final-area enemy roster, finished boss fights, random layouts, advanced adaptive AI, final visuals.

### 3A — Controller gameplay input and navigation baseline

- [ ] **Dependencies:** G2.
- **Implement:** connect gamepad axes/buttons to existing intent/actions, dead zones and look sensitivity. Map movement, attacks, defense, secondary, interaction and pause; make test menus focus-navigable, prevent duplicate edges/mouse capture conflicts. Support device switching cleanly.
- **Deliverable:** keyboard/mouse and controller combat/movement sandbox inputs plus binding record.
- **Accept:** owner or tester can complete basic movement and combat using a controller; rebinding/context transitions work for implemented actions. Record untested hardware; final accessibility and full UI parity follow later.

### 3B — Shared enemy components, FSM and navigation arena

- [ ] **Dependencies:** G2.
- **Implement:** reusable health/combat, perception and finite states (idle, seek, pursue, wind-up, attack, recover, dead; only required variations). Integrate navigation intent with actor movement authority, pre-authored test navigation surfaces and rate-limited path queries; avoid physics determinism promises.
- **Deliverable:** reusable enemy definition and actor scene, navigation/perception sandbox.
- **Accept:** enemy can navigate valid ground routes, react to target, telegraph/attack/recover, handle invalid path gracefully and die once; unit-test state guards and local signals.

### 3C — Basic graveyard melee enemy

- [ ] **Dependencies:** 3B.
- **Implement:** first graveyard archetype (candidate Gravekeeper), recognizable pursuit, attack telegraph, committed strike and recovery, damage resolution and encounter-ready ID; graybox visual/audio cues.
- **Deliverable:** complete reusable standard melee behavior.
- **Accept:** attack can be evaded/parried under stated rules, no damage before active window, dead enemy cannot continue attacking; owner can read and exploit recovery.

### 3D — Mobile and ranged graveyard threats

- [ ] **Dependencies:** 3C.
- **Implement:** mobile pursuer and ranged pressure archetypes (candidate Bonecrawler and Gravewatcher) using the same FSM/component contracts, distinct range/telegraph/attack patterns, projectiles where appropriate. Stage them as two separate PRs if scope warrants.
- **Deliverable:** three representative standard graveyard enemies.
- **Accept:** roles are distinguishable; ranged enemies respect line-of-sight and obstruction; mobile enemy pressures movement without unavoidable damage; all register and resolve deaths once.

### 3E — Boss phase controller and encounter roster fixture

- [ ] **Dependencies:** 3D.
- **Implement:** dedicated boss phase controller for scripted threshold transitions and attack pool selection; use an illustrative test boss, not final art or complete boss fight. Establish encounter roster identity, registration and valid completion events; distinguish legitimate death from unexpected despawn.
- **Deliverable:** phase-controlled boss test and encounter-ready actor contracts.
- **Accept:** threshold transitions happen once, attack/phase interruption defined, missing/despawned actors do not award unearned completion; test multi-enemy registry.

### 3F — Mixed combat arena and enemy performance review

- [ ] **Dependencies:** 3A, 3E.
- **Implement:** multi-role group arena, debug state/path/hit display, test awareness/perception, telegraphs, mixed movement and encounter-ready identities. Profile a provisional representative enemy count; optimize only demonstrated bottlenecks.
- **Deliverable:** enemy sandbox and documented behavior/known limitations.
- **Accept:** player can survive by movement, weapon mastery and prioritization; repeated arena resets clean up actors; no path spam or reproducible critical AI bugs, controller interoperates.

**Gate G3:** approve at least three distinct standard enemy roles, reusable boss-phase mechanism and controller gameplay baseline. Maintain graybox until a fair combat loop is established.

## 7. Phase 4 — Procedural world and encounters

**Objective:** generate a complete connected area from authored modules, validate progression and navigation, and support encounter activation and discovery.  
**Prerequisite:** G3.  
**Out of scope:** complete art kits for all three areas, final loot balancing, persistence, room streaming, unlimited random geometry, alternate bosses.

### 4A — Module and connector authoring contract

- [ ] **Dependencies:** G3.
- **Implement:** RoomDefinition, stable module/socket IDs, grid footprints, local origin, compatible socket types/orientation/elevation/clearance, typed spawn/gate/reward/map markers. Prototype a small graybox entrance, connector/junction, combat and boss-capable endpoint kit. Determine cell size/rotation policy from movement and navigation tests; cap unused sockets.
- **Deliverable:** reusable module scene convention and validation/authoring guide.
- **Accept:** known socket pairs snap precisely, all allowed transforms preserve player clearance, incompatible pairs and invalid metadata are rejected; manual walk-through for seams.

### 4B — Seed derivation and graph-first logical generation

- [ ] **Dependencies:** 4A.
- **Implement:** stable versioned seed derivation, separate layout/encounter/reward/effect streams and stable content ordering. Build connected graph with start, convergent boss, required encounter gates, guaranteed altar opportunity, optional branches/challenges and rare hidden alternatives. Place role/constraint intent before geometry.
- **Deliverable:** pure-data graph generator and diagnostic graph output.
- **Accept:** repeated compatible seed/revision reproduces graph; cosmetic or loot random draws do not alter layout, required path/altar/boss valid, graph gate dependencies do not self-lock; unit-test adversarial fixtures.

### 4C — Physical placement, validation and fallback

- [ ] **Dependencies:** 4B.
- **Implement:** solve module assignments/orientations and grid placement from graph; validate footprints, sockets, gate-aware reachability, spawn and clearance, capped unused connectors. Bound retries/solve time and use a prevalidated fallback layout; abort safely if fallback invalid. Store seed, accepted attempt and layout signature; instantiate only a validated plan.
- **Deliverable:** deterministic candidate AreaManifest generation and fallback fixture.
- **Accept:** forced placement failure reaches bounded fallback; no illegal overlap or required path relying on advanced traversal; candidate batch of at least 100 seeded graybox plans logged (provisional threshold), including failures/retries and validation costs.

### 4D — Complete area loading and navigation seams

- [ ] **Dependencies:** 4C, 3B.
- **Implement:** area loader instantiates one complete area, transforms pre-authored navigation meshes, creates validated region connections/explicit links with traversal behavior and waits for synchronization. Validate player/enemy spawn reachability, permitted gates and seams. Teardown clears nodes/signals/navigation.
- **Deliverable:** playable generated graybox area loader plus nav-link test scenes.
- **Accept:** player/enemies navigate each intended route, optional advanced routes don't trap AI, repeated load/unload leaves no stale navigation or duplicate actors; invalid scene/fallback produces technical error without run penalty.

### 4E — Encounter templates, activation and gates

- [ ] **Dependencies:** 4D, 3E.
- **Implement:** authored encounter definition and activation zones; resolve eligible roster variations at activation via encounter stream. Register required identities, handle mandatory magical/environmental gates and optional bypasses, completion/reward entitlement IDs and safe failure handling. Provide hooks for future rite-modified encounters, not actual rite effects yet.
- **Deliverable:** template-based mixed encounters, mandatory and optional paths.
- **Accept:** same encounter activation resolved once; gates unlock only on legitimate completion; optional route may be bypassed/revisited; despawn cannot grant completion; tests demonstrate no self-lock or repeated entitlements.

### 4F — Discovered-module map and environmental challenge markers

- [ ] **Dependencies:** 4D, 4E.
- **Implement:** area discovery state and 2D Control graph presenter; current room/floor, discovered connectors and known markers; no unexplored secrets revealed. Add environmental reward/challenge/altar markers and optional traversal failure state using placeholder reward entitlements.
- **Deliverable:** playable map, discovery and optional challenge demonstration.
- **Accept:** hidden routes remain hidden until discovery, map updates at module changes and doesn't leak other areas; failed challenge cannot reclaim reward by re-entering, normal route remains accessible.

### 4G — Generation stress testing, renderer benchmark and selection

- [ ] **Dependencies:** 4F.
- **Implement:** build repeatable representative low-poly scene with comparable lighting/materials, enemy load and switchable retro-effect prototypes. Benchmark Compatibility, Mobile and Forward+ on agreed available hardware; document frame/time percentiles, CPU/GPU/memory where measurable and visual limitations. Extend seed regression batch, full-scene path/clearance checks and generation/loading metrics. Review fallback rates and retry budgets.
- **Deliverable:** renderer benchmark/decision record, seed/validation report and documented module constraints.
- **Accept:** all three renderer results available or explicit blocker; owner selects renderer based on evidence (never pretend unsupported backend was measured). Valid layouts and fallback behave reliably, navigation/gates map correctly. Approve only after regressions fixed; tune final graphics targets later.

**Gate G4:** playable varied generated graybox area containing boss route, optional path, guaranteed altar marker, encounter gates and discovered map; recorded seed and validated fallback; selected production renderer follows representative benchmark before production art work.

## 8. Phase 5 — Run progression and Last Rites

**Objective:** connect encounters, temporary build, currencies and safe transition to an authoritative run lifecycle, initially in memory.  
**Prerequisite:** G4.  
**Out of scope:** fully populated content roster, polished sanctuary, durable JSON suspension, narrative endings, multi-profile systems.

### 5A — RunController, RunState and lifecycle

- [ ] **Dependencies:** G4.
- **Implement:** run identity/root seed, tagged lifecycle states, start/fail/area-clear/terminal requests and area ownership. Preserve player runtime/loadout/modifiers through safe scene transitions, clear area-local nodes, dispose temporary state on termination. Use small test area pair and sanctuary placeholder; terminal handling once.
- **Deliverable:** end-to-end in-memory start → play → transition → next area or fail loop.
- **Accept:** one active gameplay area, no state leak between attempts, no double transition or stale subscriptions; run identity/seed retained across area replacement.

### 5B — Reward entitlement, pickups and currency separation

- [ ] **Dependencies:** 5A.
- **Implement:** centralized reward resolve/claim with stable IDs and independent reward streams; environmental loot, encounter rewards, healing and Kingdom Coin; separate temporary run balance from permanent Soul Fragment entitlement interface (in-memory pending permanent handling until Phase 6). Expose validated purchase/insufficient funds operations.
- **Deliverable:** claimable representative rewards, currency HUD and test shop.
- **Accept:** legacy repeated events, re-entry and interaction cannot duplicate claim; purchases reject insufficient balance; Kingdom Coin resets after attempt, permanent entitlement distinct from temporary healing/coin.

### 5C — Ordinary upgrades and runtime effect framework

- [ ] **Dependencies:** 5B, 2A.
- **Implement:** UpgradeDefinition with rarity, eligibility, stack caps/unique rules and source IDs; stats modifiers and modular scoped effect lifecycle (activate, trigger, cleanup, save-relevant state). Representative flat/percent modifier plus one event-driven effect; centralized offer filtering and acquisition, no unbounded proc chains.
- **Deliverable:** testable upgrade choice screen, sample upgrades and build display.
- **Accept:** unique duplicate rejected, stack cap enforced, source removed without damaging other modifiers, repeat-trigger recursion bounded, no shared definition mutation or effect leak after reset.

### 5D — Last Rites altar, acceptance rules and cursed effects

- [ ] **Dependencies:** 5C, 4E.
- **Implement:** LastRiteDefinition, disclosed cost/benefit, eligible offer generation, guaranteed and rare hidden altar placement integration. Central per-area acceptance and atomic effect application, including a defined future encounter risk effect. Decline never consumes acceptance; previous-area rites persist through run. Test regular and conditional drawbacks using sample definitions (candidate Fragility, Hunger or Greed; final balance open).
- **Deliverable:** altar screen and demonstrable risk/reward builds.
- **Accept:** one accepted rite across all altars in one area, new area's limit independent, repeated acceptance rejected, both effects commit or neither, no retroactive changes to already resolved encounters; no invalid mandatory routes.

### 5E — Safe transition choice, shop and secondary replacement

- [ ] **Dependencies:** 5D, 2E.
- **Implement:** authored safe room/controller with free heal-or-upgrade choice once, optional Kingdom Coin purchases including representative healing/upgrade/secondary replacement. Store pending offers, choice consumed state and purchase entitlement IDs in RunState. Bind scoped UI presenters; transition only after valid continue request.
- **Deliverable:** playable transition interaction with carry-forward build and currency.
- **Accept:** choose only one free reward, no reroll by reopening UI, invalid purchase rejected, secondary replaced cleanly; integrity, upgrades, rites and remaining coins persist into next test area.

### 5F — In-memory roguelite integration and build validation

- [ ] **Dependencies:** 5E.
- **Implement:** complete compact test run with encounter, optional reward, rite, boss fixture, safe transition and fail/success outcome. Test diverse temporary builds, fixed area difficulty and optional eligible rite-driven increases. Check commit ordering and run/effect teardown.
- **Deliverable:** repeatable systems-test run, regression report and balanced-enough provisional rates.
- **Accept:** repeated runs vary by seed; reward states and modifiers cleanly reset on end; per-area restriction, no duplicate reward/choice and terminal handling once; owner understands reward/rite tradeoffs.

**Gate G5:** demonstrate coherent in-memory run progression from start through at least one transition and terminal outcome with temporary build/currency and permanent entitlement separation. Do not advertise saves yet.

## 9. Phase 6 — Sanctuary and persistence

**Objective:** introduce the permanent hub, unlocks and reliable single-profile/safe-point persistence.  
**Prerequisite:** G5.  
**Out of scope:** multiple profiles, cloud saves, automatic checkpoints anywhere, recovery of every crash, complete narrative or all permanent content.

### 6A — Versioned profile schema and reliable save service

- [ ] **Dependencies:** G5.
- **Implement:** single versioned JSON profile, separate settings, Run/Profile data separation and stable IDs; validated defaults, exact types, migration hooks, safe transactional writes with temp/replacement/backup policy, usable error messages. Implement permanent transaction IDs/ledger foundation and test fixtures rather than saving live scene nodes.
- **Deliverable:** temporary-directory-safe profile tests, load/create/save API and schema documentation.
- **Accept:** valid profile round-trips; malformed/incompatible data rejected safely, last-good data preserved on failed writes; tests cover interruption boundaries and no real player-save overwrites.

### 6B — Permanent currency, milestones and purchase unlocks

- [ ] **Dependencies:** 6A, 5B.
- **Implement:** commit Soul Fragments and discoveries/milestones idempotently at justified documented boundaries; distinguish eligibility from purchased ownership. Add representative unlock/purchase transaction, starter equipment always accessible and profile flags for sanctuary growth. Exact milestone reward rates subject to owner balancing.
- **Deliverable:** permanent progression service with test upgrade/weapon eligibility fixture; do not implement a new complete core weapon yet.
- **Accept:** currency/unlock atomic and durable, insufficient funds and repeated reward events safe, terminal attempts cannot duplicate milestone credit, failure retains already committed progress.

### 6C — Authored sanctuary, loadout selection and reconstruction

- [ ] **Dependencies:** 6B, 2E.
- **Implement:** compact graybox permanent graveyard sanctuary, apprentice placeholder interaction, loadout presenter choosing owned core/secondary, start run and reconstruction after collapse; visual growth driven by profile flags. Keep run creation explicit; optional training location reserved.
- **Deliverable:** playable hub that starts and ends an attempt.
- **Accept:** valid starter longsword/both secondary choices, locked weapons unavailable without eligibility/purchase; collapse returns hub promptly, progression displayed, new run has clean temporary state.

### 6D — Suspended-run JSON snapshot and migration constraints

- [ ] **Dependencies:** 6A, 5E, 6C.
- **Implement:** separate versioned suspended-run data capturing exact seed/compatible revisions, area/transition identity, build, effect state, rite counts, coin, integrity, loadout runtime, pending choices, reward/claim flags and random indices/state as required. Use stable IDs and lossless 64-bit seed serialization. Only allow suspension from a permitted safe transition, validate all fields/content.
- **Deliverable:** snapshot codec, restore-preparation path and fixtures.
- **Accept:** round-trip safe transition precisely, preserves pending/consumed free choice and shop offers, rejects unknown IDs and invalid area/rite counts, no combat/scene references saved; no arbitrary checkpoint action.

### 6E — Strict single-use resume, ledger and interrupted-write handling

- [ ] **Dependencies:** 6D, 6B.
- **Implement:** tested cross-file commit protocol (two JSON files are not automatically transactional), eligibility/consumed/terminal attempt generation records; prepare inactive restore, durably consume before handing control back; invalidate older/terminal snapshots and stale backups. Initial strict policy forfeits active attempts interrupted outside permitted suspension. Show clear invalid-save/forfeit messages. Never roll back ledger to revive a consumed run.
- **Deliverable:** real suspend/Continue flow and fault-injection test matrix.
- **Accept:** continue once, later legal transition may suspend anew; replaying an old copy cannot grant duplicate rewards/revive run; injected interruptions at commit steps preserve consistent profile or report recoverable error; strict policy documented, crash-recovery evaluation remains Phase 10.

### 6F — Sanctuary/run integration and persistence regression

- [ ] **Dependencies:** 6E.
- **Implement:** full start → seeded test area → safe transition → suspend/relaunch/continue → fail or finish → sanctuary; exercise saving and profile transactions on available Windows/Linux targets, controller focus for menus, inspect memory/listener teardown. Use backups only per validated policy.
- **Deliverable:** lifecycle regression suite, manual test instructions and reliable first systems milestone.
- **Accept:** selected loadout, integrity, upgrades, accepted rites, coins and pending reward state preserved; permanent progress exactly once; terminal state clears active run. Record untested cross-platform checks as pending.

**Gate G6:** owner conducts an actual suspend/restart/continue and failure loop; verifies permanent unlocks and profile reliability. No unapproved mid-area saves. Mark strict-shutdown tradeoff as explicit pre-release review item.

## 10. Phase 7 — Graveyard vertical slice

**Objective:** ship a coherent development build of the first area with original identity and the complete repeatable gameplay loop.  
**Prerequisite:** G6 and production renderer decision G4.  
**Out of scope:** production town/castle, full weapon roster, additional bosses/endings, extensive postgame or final release polish.

**Working slice content budget (GDD):** 6–10 handcrafted modules, three standard enemies, one initial boss, longsword and both starting secondaries, approximately ten ordinary upgrades, 3–5 Last Rites and 8–12 minutes successful graveyard pacing. Counts are targets for validation, not a reason to add filler. An approved scope adjustment is preferable to unfinished content.

### 7A — Graveyard content and art pipeline

- [ ] **Dependencies:** G6, G4.
- **Implement:** establish approved original art direction, scale/pivots, low-poly model/material conventions and asset provenance. Create/import graveyard-specific modular kit (crypts, tombstones, paths, terrain, arena, altars, hidden route) based on validated sockets/nav rules; maintain collision readability. Begin with a small pair of production-like modules before extending to target count.
- **Deliverable:** coherent reusable graveyard kit and authoring checklist.
- **Accept:** compatible generated modules connect/traverse at speed, nav seams valid, collision and visual boundaries readable; no unlicensed assets or copied level layouts.

### 7B — Enemy presentation and initial graveyard boss

- [ ] **Dependencies:** 7A, 3E.
- **Implement:** adapt three standard graveyard roles to approved model/animation/telegraph direction; create one fixed initial boss using phase controller (Warden of the Graves candidate). Define moves/phase thresholds, readable recovery, navigable arena and outcome; do not finalize unapproved boss identity without review.
- **Deliverable:** playable graveyard boss and standard enemy content.
- **Accept:** boss attacks readable/evadable, phase changes once, no blocked routes, boss death grants legitimate completion once; initial boss fixed, alternative bosses deferred.

### 7C — Upgrade and Last Rites slice content

- [ ] **Dependencies:** 7B, 5D.
- **Implement:** author and test a representative ~10 ordinary upgrades and 3–5 rites using existing data/effect contracts. Include rarity, universal/eligible weapon effects, meaningful stack and unique behavior, disclosed risk/reward and recovery interactions. Add small exploration rewards/secret discovery; balance effects in actual encounter contexts.
- **Deliverable:** slice reward pools and authored altar/loot variants with descriptions.
- **Accept:** every offered effect has meaningful eligibility, descriptions match implemented effects, caps and costs validated, accepted combinations remain winnable, no automatic global stat mutation.

### 7D — Sanctuary visuals, optional training and narrative introduction

- [ ] **Dependencies:** 7A, 6C.
- **Implement:** cohesive compact sanctuary with apprentice, loadout, progression/growth indicators and optional practice stations; first-run contextual movement/combat prompts tracked via profile. Deliver brief original dialogue establishing immortal skeleton's quest and dry humor; characters remember prior attempts, no compulsory repeated exposition.
- **Deliverable:** onboarding and reconstruction loop understandable without reading design docs.
- **Accept:** tutorial skippable, ordinary route completable without advanced movement, first-time prompts don't repeat every run unnecessarily, dialogue text/subtitles readable.

### 7E — Retro presentation, audio, settings and interface cohesion

- [ ] **Dependencies:** 7B, 7D.
- **Implement:** configurable hybrid PS1-inspired rendering using chosen renderer; scalable presentation and essential FOV/sensitivity, camera effects, resolution/retro controls. Add original/licensed combat, movement, healing/rite and environment sounds; gothic medieval atmosphere with aggressive electronic percussion using approved original music or placeholder where not ready. Connect local emitters and music state without making audio authoritative. Polish HUD/map/altar/pause/controller focus.
- **Deliverable:** substantially coherent slice presentation and working settings.
- **Accept:** disabling retro/motion/audio effects preserves hit readability and playability; settings persist, important cues visually legible, controller menus work, asset sources documented.

### 7F — Graveyard run integration, difficulty and pacing

- [ ] **Dependencies:** 7C, 7E.
- **Implement:** integrate all slice scenes and systems: sanctuary → generated graveyard → fixed boss → real safe transition with free choice/shop/suspend → return-to-test endpoint or next-area placeholder. Ensure placeholder exit is clearly a development-only slice boundary, not final story. Test multiple seeds, route diversity, optional challenges, ordinary recovery and rite risk. Measure successful pacing toward 8–12 minutes; tune Resources only as needed.
- **Deliverable:** repeatable complete first-area vertical slice.
- **Accept:** players can fail/reconstruct or clear and suspend; rewards and progression transparent; no unwinnable seed or softlock; normal movement route valid; accepted rites never exceed one.

### 7G — Vertical slice playtest, exported builds and expansion decision

- [ ] **Dependencies:** 7F.
- **Implement:** build/export Windows and Linux development builds with matching templates; execute representative seed batch, combat/run/persistence regressions and actual playtests. Record frame-time/loading metrics on agreed hardware; profile bottlenecks and compare configured targets. Log defects by severity, pacing, readability, reward choices and movement feel; prioritize fixes before expansion.
- **Deliverable:** graveyard slice build(s), test/benchmark report, owner review packet and revised content/schedule estimate.
- **Accept:** owner approves end-to-end fun and loop, repeatable builds, valid generation and progression, no known critical blockers. If not accepted, iterate within Phase 7; town/castle remain gated.

**Gate G7 — Major go/no-go:** create a playable checkpoint/tag after approval. This is the first coherent game experience; only then authorize scope expansion. Review art/content production velocity and hardware targets using actual evidence.

## 11. Phase 8 — Town expansion

**Objective:** demonstrate that the same architecture supports a distinctive second area and a true inter-area progression loop.  
**Prerequisite:** G7 owner-approved expansion.  
**Out of scope:** complete castle, final ending implementation, redesigning working generator solely to accommodate new art.

### 8A — Town topology and modular content kit

- [ ] **Dependencies:** G7.
- **Implement:** approve original town environment and area-specific encounter density, build streets, junctions, rooftops, checkpoints and optional elevated routes as compatible modules. Use existing graph/socket/NavMesh contracts; add variants, not generator forks, unless justified and approved.
- **Deliverable:** AreaDefinition, town module pool and validated fallback.
- **Accept:** multi-route layouts converge at boss, mandatory paths require basic traversal, roof/secret routes optional, gate and nav connections valid across tested seeds; no hidden geometry leaks on map.

### 8B — Town enemy roles and encounter composition

- [ ] **Dependencies:** 8A.
- **Implement:** owner-approved town-specific roles (candidate guard, reach-denial fighter, ranged rooftop threat, plus others as budget supports) and template variations with fixed higher area baseline. Use existing FSM, projectiles, effects and explicit navigation behavior; avoid health-only difficulty increases.
- **Deliverable:** distinct town roster and required/optional encounter templates.
- **Accept:** roles exert readable different pressures, no impossible rooftop path requirements, encounter variations resolve once at activation; old graveyard enemies still function.

### 8C — Town boss and area-specific rewards/presentation

- [ ] **Dependencies:** 8B.
- **Implement:** one fixed initial town boss using dedicated phase controller (Grand Inquisitor candidate), approved arena/attacks and recovery windows; area-specific atmosphere, original/licensed audio, reward/discovery/altar markers and optional movement challenges. Preserve prior build/rite effect semantics.
- **Deliverable:** coherent second-area content, boss and reward pool.
- **Accept:** boss completion once and valid arena routes, area has guaranteed altar and hidden alternatives eligible, maximum one accepted town rite; earlier rites remain active without retroactive encounters.

### 8D — Graveyard-to-town transition and second safe point

- [ ] **Dependencies:** 8C, 6E.
- **Implement:** replace slice placeholder with real town loading; implement authored town-to-castle safe transition boundary. Persist next-area identity, offers and state; use same run/area services and strict suspension. Test run start from existing profile, both transitions, decline/accept choices and continue once.
- **Deliverable:** playable linked two-area route with two valid safe locations (castle endpoint placeholder until G9).
- **Accept:** area-local references disposed, carry-forward loadout/integrity/upgrades/rites/coin exact; one free choice per transition; suspend/relaunch at either permitted transition, no duplicate rewards.

### 8E — Two-area pacing, regression and playtest gate

- [ ] **Dependencies:** 8D.
- **Implement:** sample seeds and full two-area attempts, test all relevant compatibility paths, old saves/migrations, controller UI and measured load/frame times. Tune against ~11-minute graveyard / ~13-minute town illustrative pacing without forcing exact times; use complete-run 30–45-minute direction.
- **Deliverable:** two-area milestone build and regression/benchmark record.
- **Accept:** meaningful visual/encounter variety and escalating difficulty, no blocking cross-area or save regressions; owner approves town before castle production.

**Gate G8:** a coherent two-area run with robust transitions and persistence. Confirm new content can use existing architecture without duplicating core systems.

## 12. Phase 9 — Castle and narrative resolution

**Objective:** complete the three-area baseline run, initial bosses and player's ultimate choice.  
**Prerequisite:** G8.  
**Out of scope:** unbounded new weapon/alternate-boss roster, all optional endings unless approved, postgame difficulty expansion, detailed release certification.

### 9A — Castle modular kit, topology and traversal

- [ ] **Dependencies:** G8.
- **Implement:** original castle kit (ramparts, barracks, grand halls, towers, prison approach), distinct scale/hazard/vertical features with accessible basic routes. Add AreaDefinition, validated fallback, map markers, guaranteed/hidden altar logic and optional challenge routes.
- **Deliverable:** validated generated castle layout and production-like modules.
- **Accept:** final boss reachable with any allowed starting build, advanced movement optional, graph and physical constraints pass regression seed tests, nav/hazards telegraphed and compatible.

### 9B — Castle opponents and final encounter composition

- [ ] **Dependencies:** 9A.
- **Implement:** approved castle-specific roles (candidate knight, marksman, heavy melee, spellcaster; prioritize budget), varied attack/positioning patterns and mixed encounters. Data-driven difficulty escalates by area, not elapsed time; apply eligible rite risk at activation.
- **Deliverable:** distinctive final-area enemy roster and encounter pools.
- **Accept:** readable counters and fair navigation, varied viable player builds, roster IDs/gate behavior correct; regression across earlier area mobs.

### 9C — Initial final boss and rescue access

- [ ] **Dependencies:** 9B.
- **Implement:** one approved final boss (King's Executioner candidate) with phase controllers, arena, telegraphs, recovery and properly validated post-boss exit to imprisoned necromancer. Integrate terminal progression request after narrative resolution, not arbitrary enemy deletion.
- **Deliverable:** fixed initial final boss, playable rescue sequence entry point.
- **Accept:** attack/phase logic consistent, final boss can be defeated with baseline loadout without permanent stat grind, legitimate completion grants access once, no softlocks.

### 9D — Story state, choice and ending persistence

- [ ] **Dependencies:** 9C, 6B.
- **Implement:** owner-approved brief milestone conversations, apprentice/necromancer interaction, rescue and player choice of skeleton's ultimate fate. Design and approve actual ending conditions before implementation; implement standard choice outcomes and flags, with extensible additional-ending eligibility (additional discoverable ending content finalized in 10B). Characters remember attempts; map resets not literal time-loop lore. Completion never deletes save or prevents continued play.
- **Deliverable:** cohesive baseline narrative from sanctuary to rescue, ending selection and durable outcome transactions.
- **Accept:** choices visibly consequential, outcome recorded once, repeated completion cannot duplicate reward; player can return to sanctuary/start another run; save terminal state not resumable.

### 9E — Full-run alpha integration, pacing and regression

- [ ] **Dependencies:** 9D.
- **Implement:** complete graveyard → town → castle route, both safe transitions and final outcome. Test multiple representative seeds, both starting secondaries, ordinary/rite-modified builds including up to three accepted rites, no-rite route, failures in every area, suspend/restart at both transitions. Measure successful full-run duration toward 30–45 minutes; tune encounter density and traversal pace without forcing advanced challenges.
- **Deliverable:** feature-complete alpha build and full-run test report.
- **Accept:** baseline viable on Windows/Linux test targets, profiles correct on failure and victory, unique/reward constraints hold across all areas, owner accepts three-area gameplay and ending experience; unresolved content/polish logged explicitly.

**Gate G9:** full playable three-area alpha, initial bosses and narrative choice. No expansion required to make the baseline viable. Record remaining release obligations and approve content scope before polish.

## 13. Phase 10 — Polish, replayability and release preparation

**Objective:** harden the game, finish confirmed replay features and publish only after release gates pass.  
**Prerequisite:** G9.  
**Out of scope:** changing the game's genre, networking/multiplayer, speculative engine replacements, unapproved scope expansion. Optional content volume is approved based on actual capacity.

### 10A — Additional weapons and permanent unlock content

- [ ] **Dependencies:** G9.
- **Implement:** approve a limited roster of additional distinct core and secondary weapons from GDD candidates; deliver each weapon in its own subtask/PR using existing definitions, attack timeline, defense and secondary contracts. Author milestone eligibility, purchase pricing, sandbox practice and weapon-specific upgrade eligibility. Extend sanctuary visual growth/available pools.
- **Deliverable:** approved additional unlockable options; provisional full-roster targets (six core and six secondary) are not automatically release commitments.
- **Accept:** each unlock milestone and purchase validated once, new weapons offer genuinely distinct play, initial build remains viable, every weapon has combat timing/defense/regression and owner playtest evidence.

### 10B — Alternate bosses, additional endings and postgame challenges

- [ ] **Dependencies:** 10A, 9D.
- **Implement:** design and approve specific unlock requirements and bounded optional difficulty modifiers, alternative bosses and discoverable additional endings. Implement in separate sub-PRs per boss/modifier/ending. Use eligible selection only after unlocking; keep initial boss per area until alternatives eligible, modifiers opt-in and explicit. Reuse generation constraints and terminal ledger.
- **Deliverable:** approved replayability features, initial completion unlocks and additional ending content.
- **Accept:** no alternative boss before unlock, no difficulty change unless opted in, normal runs still completable, ending flags durable and discoverable, each alternate validated in compatible arenas and multiple seeds.

### 10C — Balance, playtests and accessibility

- [ ] **Dependencies:** 10A, 10B.
- **Implement:** structured playtests with novice/experienced players where available; measure movement mastery, recovery, reward rarity/stack caps, rite tradeoffs, area pacing and economy without permanent mandatory grind. Refine optional training and contextual guidance. Finish input rebinding, controller navigation and prompts, settings, HUD scale/contrast/crosshair, motion and audio/subtitle controls.
- **Deliverable:** documented balance changes, input/accessibility checklist and feedback log.
- **Accept:** successful full-run pacing aligns with target for intended player cohort; content readable without retro effects or audio reliance; controller/keyboard playable all menus, no blocking balance combinations; owner approves.

### 10D — Crash-recovery decision and save hardening

- [ ] **Dependencies:** 10C, 6E.
- **Implement:** evaluate strict-suspension player experience and propose bounded unexpected shutdown recovery versus retaining strict policy. Obtain owner approval; if recovery adopted, implement in separate scoped task consistent with safe transitions, consumed/terminal ledger and no unlimited reload. Test migration, corruption, interrupted writes, invalid backup and unsupported content IDs on Windows/Linux with temporary fixtures.
- **Deliverable:** approved crash policy record, clear user-facing behavior, fault-injection matrix and validated save migration/recovery path.
- **Accept:** no old terminal/consumed snapshot restoration, profile/currency integrity maintained, visible handling on invalid save or interruption. If strict remains, explicitly communicate forfeiture outside permitted suspension; no unsupported promise of crash recovery.

### 10E — Measured optimization and performance gates

- [ ] **Dependencies:** 10C, 10D.
- **Implement:** run repeatable representative benchmarks on agreed low-end/typical reference machines (candidate 1080p/60 FPS with scaling; approve actual thresholds and spec). Profile dense combat, generation, navigation, shader/retro costs, area transition, memory and repeated runs. Optimize measured bottlenecks only; preserve readability and deterministic generation contracts. Document graphics presets and effects compatibility.
- **Deliverable:** benchmark report, selected minimum/recommended specs, documented performance settings and evidence for optimizations.
- **Accept:** measured targets met or transparently adjusted by owner; retest after optimization, no critical regression or progressive memory leak on repeated attempts. No claim of universal frame rate or hardware support.

### 10F — Release builds and regression matrix

- [ ] **Dependencies:** 10E.
- **Implement:** pinned Godot export templates and Windows/Linux presets, repeatable packaging scripts, release logging/privacy policy and asset attribution/licenses. Exclude dev cheats/debug UI from release; test startup/input/settings, representative seeded layout batches, full runs, failure, suspension, new progression and ending variants, platform paths and clean installs with disposable profiles.
- **Deliverable:** tested release-candidate packages, checksums/version, test results and release notes.
- **Accept:** real target OS smoke/full-run tests pass on agreed hardware, no critical/major unresolved issues, no missing licensed assets or accidental dev content, version and compatible schema documented. CI on PRs remains headless; exports smoke-tested at milestone.

### 10G — Final owner review, release decision and archive

- [ ] **Dependencies:** 10F.
- **Implement:** review open bug list, owner-approved release content scope, platform/distribution requirements (commercial release logistics handled separately), benchmark evidence and save compatibility. Record release decision, known non-blocking defects, roadmap follow-ups, tag the approved commit only with authorization.
- **Deliverable:** release-readiness checklist and owner-approved build or explicit hold list.
- **Accept:** owner authorizes release, all confirmed core requirements delivered or explicitly renegotiated, release blockers resolved. Do not publish, upload to a store or announce a date without owner authorization.

**Gate G10 — Release approval:** reliable packaged game, tested cross-platform play/persistence and controlled replay content. Decide any store, localization or marketing work separately; this document is not a launch date commitment.

## 14. Cross-phase quality and review checklist

| System | Initial proof | Integration / regression gates |
|---|---|---|
| Engine pin, testing, CI | 0A–0D | Every PR, exported milestone builds 7G/10F |
| Movement and input | 1A–1G | 2G combat, 3A controller, 4D seams, 7G/10C |
| Attack timing, defense, stats | 2A–2G | 3F mixed actors, 5C/5D effects, bosses 7B/8C/9C, 10A |
| Navigation and AI | 3B–3F | 4D validated seams, 7B/8B/9B |
| Generation and independent streams | 4A–4G | 5F actual rewards, 7G/8E/9E, 10F batches |
| Map discovery / encounter and claim rules | 4E–4F, 5B | 5F, 6F resume, 7F onward |
| Upgrades and Last Rites | 5C–5D | 6D–6E restore, 7C, 8C/9E, 10C |
| Permanent and run currency, lifecycle | 5A–5E, 6B | 6F, 7F, 8D, 9D/9E |
| Persistence and strict resume | 6A–6F | 7G, 8D, 9E, 10D/10F |
| Rendering/audio/accessibility | 4G, 7E | 7G, 8E/9E, 10C/10E |
| Unlocks, bosses, endings, replay | 6B, 7B/8C/9C | 9D/9E, 10A/10B/10F |

### 14.1 Blocking defects and triage

Treat unwinnable required route, crash on start/transition, lost permanent progression, duplicate permanent reward, stale checkpoint resurrection, repeated collision/hit exploit, invalid input lock, missing startup dependencies, and impossible terminal flow as blockers when they affect the phase's acceptance. A severe gameplay-feel failure is also a legitimate gate blocker even if tests pass. Record lesser issues with an owner-approved deferral and revisit them before release. Do not increase content scope to compensate for an unproven core loop.

### 14.2 Decisions to record, not guess

| Decision | Close at | Evidence |
|---|---|---|
| Godot pin and test framework compatibility | 0A/0C | Actual engine/test runs, version and rationale |
| Physics tick rate | 1G | 60/120 Hz comparison and owner feel |
| Movement tuning, action cancel windows | 1G/2G | Repeatable sandbox and owner playtest |
| Grid sockets, generation budgets and nav constraints | 4A/4C/4D | Authored fixtures, valid placements and paths |
| Production renderer | 4G | Compare three renderers and visual/cost tradeoffs |
| Save schemas and commit protocol | 6A–6E | Versioned fixtures, failure injection |
| Content budget and expansion scope | 7G | Actual playtest, asset effort and benchmark results |
| Narrative outcomes, unlock/milestone content | 9D/10A/10B | Owner-approved designs and regression tests |
| Shutdown recovery release policy | 10D | Owner decision, reliability tests and user messaging |
| Reference hardware, min specs and performance targets | 4G pilot, 7G refine, 10E finalize | Measured representative scenes |
| Release content and platform readiness | 10G | Approved packages and test evidence |

## 15. Task handoff template for Codex

Use this template after the repository has the documents and approved AGENTS.md. Replace the task ID/title with exactly one authorized item; do not paste the entire roadmap into every prompt.

```text
Implement Development Roadmap task [TASK_ID] — [TASK_TITLE]
for The Necromancer's Summon.

Read AGENTS.md and docs/GAME_DESIGN.md,
docs/TECHNICAL_ARCHITECTURE.md and docs/DEVELOPMENT_ROADMAP.md.
Inspect the current repository, branch and dependency status first.
Follow the task's scope, deliverables and acceptance checks.

Requirements:
- Use the approved pinned Godot version, typed GDScript and architecture.
- Preserve existing work, do not change owner-confirmed decisions.
- Work on a reviewable feature branch based on the accepted baseline.
- If prerequisites or the engine are missing, report the blocker.
- Implement only this task, including relevant tests and manual sandbox
  instructions. Do not begin the next task or add speculative systems.
- Run headless import and the project's actual automated tests.
- Record commands, test results, unrun checks and technical limitations.
- Review your diff, identify changed files and instructions for playtesting.
- Stop for manual approval. Do not merge into main or publish anything.
```

### 15.1 Example first implementation task

Once all documents and AGENTS.md are in the repo, authorize **0A only**: inspect the workspace, validate the pinned engine and establish/update only the minimal project foundation. If the local repo already contains a fresh Godot project, preserve it and verify the existing setup rather than rebuilding it. Do not tell Codex to start with movement, implement all of Phase 0 without review, or assume the current renderer is final.

### 15.2 Expected completion report

```text
Task: [ID and title]
Branch / PR:
Dependencies checked:
Implemented:
Changed paths:
Automated checks (command, actual result and test count):
Manual checks completed:
Manual playtest steps for owner:
Known issues / checks not run:
Proposed deviations requiring approval:
Ready for owner review: yes / no
```

Track each accepted task and gate in the chosen repository tracking mechanism. If architecture changes, update the TAD with the owner-approved rationale and impacted tasks; if gameplay changes, update the GDD first. Do not edit historical tests or decision logs merely to make a failing build look successful.

---

## 16. Revision history

| Version | Date | Change |
|---|---|---|
| 1.0 | December 29, 2026 | Initial phased roadmap based on GDD v1.0 and TAD v1.0; tasks are proposed and unimplemented until verified. |

**Next step:** add this document under `docs/` alongside the GDD and TAD, finalize root `AGENTS.md`, and authorize Task 0A.
