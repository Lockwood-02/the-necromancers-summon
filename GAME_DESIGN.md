# The Necromancer’s Summon

## Game Design Document

**Version:** 1.0  
**Date:** December 29, 2026  
**Status:** Design baseline — approved gameplay direction; implementation and balancing pending  
**Engine:** Godot 4.x (exact version to be chosen in Phase 0)  
**Target platforms:** Windows and Linux

> For most, death is the end. For him, it is the reward.

---

## 1. Purpose and design authority

This Game Design Document (GDD) consolidates the decisions made during the six design workshops for *The Necromancer’s Summon*. It defines the product and gameplay direction that future implementation tasks should follow. It is not an implementation specification or a claim that any system has already been built.

- **Confirmed** identifies decisions explicitly selected by the project owner or stated in the original game premise.
- **Working design** identifies a proposed interpretation or detail that supports the confirmed direction but may be changed during prototyping.
- **Target** identifies a provisional quantity, pacing goal or technical threshold to validate through playtesting.
- **Open** identifies a decision that still requires testing or approval. Codex must not treat open decisions as locked requirements.

Changes to confirmed design decisions should be discussed with the project owner and recorded in this document before implementation. Balance tuning and technical implementation details may evolve without changing the design pillars.

## 2. High concept and product identity

An immortal skeleton is desperate to be allowed to rest. Moments before his capture by the kingdom, a powerful necromancer discovers how to bestow immortality on a single minion and chooses the skeleton. The imprisoned necromancer is the only person capable of undoing the spell. With assistance from the necromancer's apprentice, the skeleton repeatedly ventures through the graveyard, the town and the castle in an effort to rescue his creator and regain control over his fate.

Every failed attempt destroys the skeleton's physical form, but the apprentice summons him again at their graveyard sanctuary. The repeated resurrection provides the narrative basis for the roguelite loop.

| Attribute | Design |
|---|---|
| Genre | First-person 3D action roguelite |
| Setting | Medieval dark fantasy |
| Tone | Gothic atmosphere with dry, understated humor |
| Combat | Fast, aggressive, movement-driven |
| Movement | Momentum-heavy; skillful bunny hopping and air strafing |
| Art direction | Hybrid PS1-inspired low-poly style with configurable retro effects |
| Run structure | Three procedurally assembled, interconnected areas |
| Successful full run | Target: 30–45 minutes |
| Meta-progression | Unlocks and expanded gameplay options rather than primarily raw stat increases |
| Primary platforms | Windows and Linux |
| Input | Keyboard and mouse first; controller after the initial combat prototype |
| Mode | Working design: offline single-player |

Inspirations include movement-focused retro first-person action games and roguelites with pre-run weapon selection. These are references for broad design principles, not instructions to reproduce another game's characters, levels, visual assets, audio, UI or exact mechanics. The project's content and implementation must have an original identity.

## 3. Design pillars

1. **Movement mastery.** Traversal is enjoyable independently of combat. Players learn to chain jumps, strafes, slides and evasive actions, gaining control and efficiency through skill.
2. **Aggressive combat expression.** Weapons and combinations of temporary upgrades support distinct approaches to fighting while remaining mobile.
3. **Death with purpose.** Failed runs reinforce the narrative, preserve lasting discoveries and provide opportunities to develop new options through the apprentice.
4. **Replayability through meaningful choices.** Different layouts, encounters, weapons, upgrades and Last Rites create varied attempts without sacrificing authored encounter quality.

A feature should strengthen at least one pillar, should not undermine the others, and should be deferred if it increases scope without improving the core loop.

## 4. Core gameplay loop

```mermaid
flowchart TD
    A[Sanctuary: choose core and secondary weapons] --> B[Begin seeded run]
    B --> C[Explore graveyard, fight and collect rewards]
    C --> D[Graveyard boss]
    D --> E[Safe transition: recovery or upgrade]
    E --> F[Explore town and defeat its boss]
    F --> G[Safe transition: recovery or upgrade]
    G --> H[Explore castle and defeat final boss]
    H --> I[Rescue necromancer and advance story]
    C --> J[Body collapses]
    D --> J
    F --> J
    H --> J
    J --> K[Apprentice reconstructs skeleton]
    K --> L[Retain permanent progress and unlock options]
    L --> A
    I --> L
```

### 4.1 During an attempt

- Select an initial core weapon and one secondary weapon at the sanctuary.
- Traverse interconnected modules, discovering optional routes and encounters.
- Defeat required encounters and area bosses; optional encounters and traversal challenges provide additional rewards.
- Acquire randomized upgrades through encounter rewards and environmental loot.
- Choose whether to accept a Last Rite in each area.
- Manage structural integrity, Kingdom Coin, weapon usage and temporary bonuses.
- Continue through safe transition locations, preserving the current build.

### 4.2 End of attempt

Failure returns the player to the sanctuary. Temporary upgrades, active Last Rites and unspent Kingdom Coin are lost. Soul Fragments, unlocks, milestones and recorded discoveries persist. A successful attempt advances the narrative and unlocks further options. Completing an ending never deletes the save or prevents continued play.

## 5. Player movement and traversal

**Confirmed:** momentum-heavy first-person movement; holding jump enables automatic consecutive hops, while movement timing and air strafing reward skill. Advanced movement challenges are optional and contain valuable rewards. Standard routes do not require advanced parkour.

### 5.1 Working movement specification

| Mechanic | Intended behavior |
|---|---|
| Ground movement | Responsive acceleration and deceleration, with configurable movement physics |
| Sprint | Rapid traversal; no stamina requirement for ordinary locomotion |
| Jump / auto-hop | Holding jump queues consecutive jumps upon landing; skilled routing preserves and builds momentum |
| Air strafing | Directional influence and acceleration while airborne |
| Slide | Low posture and momentum preservation; enables movement through selected obstacles |
| Dash | Short directional burst; limited by charges or cooldown rather than a general movement stamina meter |
| Wall jump | Redirects movement from appropriate walls |
| Mantling | Climbs appropriately marked reachable ledges |
| Weapon movement | Certain attacks propel or redirect the player without unnecessarily cancelling momentum |

Core movement should remain useful to beginners while providing a high mastery ceiling. Movement physics must be predictable, frame-rate independent under normal operation, and robust to slopes, stairs, seams between modules, low ceilings and collisions. The movement controller should be playable in an empty graybox sandbox before combat is implemented.

Open balance decisions: acceleration, deceleration, friction, hop speed gain, maximum permitted speed, dash charge count, cooldown, invulnerability (if any), wall-jump constraints, camera response and thresholds for mantling. These must be exposed for tuning rather than treated as final constants.

### 5.2 Traversal challenge rules

- Challenges are optional, not required to reach a boss or exit.
- Successful completion can grant upgrades, healing, currency or unlockable discoveries.
- Failure loses that challenge's reward opportunity without additional punishment. A convenient reset or safe return to the ordinary route should be provided; the failed challenge itself must not impose damage or end the run.
- Navigation and reward placement must remain compatible with all unlocked weapons and accepted rites.

### 5.3 Input and camera (working defaults)

| Action | Default candidate |
|---|---|
| Move / look | WASD / mouse |
| Jump and auto-hop | Space (hold for consecutive jumps) |
| Sprint | Left Shift |
| Slide | Left Ctrl |
| Dash | F |
| Primary attack | Left mouse button |
| Core weapon ability / defense | Right mouse button or dedicated binding, depending on weapon |
| Secondary weapon | Dedicated binding; key to be selected during control testing |
| Interact | E |
| Map / pause / build overview | Dedicated UI bindings, TBD |

The bindings are provisional and must be rebindable. No independent universal block or parry is mandated. Controller support follows the initial combat prototype; input design must not assume that every action requires a keyboard-only binding.

## 6. Combat and survivability

**Confirmed:** fast and aggressive first-person combat; defense relies primarily on movement plus blocking or parrying specific to selected weapons; health recovery combines combat recovery with environmental healing.

The player should be encouraged to engage enemies while traversing an arena rather than stop for each fight. Enemy telegraphs, target selection, positional awareness, weapon timing and recovery opportunities create meaningful decisions.

### 6.1 Structural integrity (working terminology)

Health represents the skeleton's physical structural integrity, not biological life. At zero integrity, the character collapses, the run ends, and the apprentice reconstructs him at the sanctuary. The immortality spell remains intact until the narrative resolves it.

Candidates for recovery:

- Bone fragments dropped by defeated enemies, collected through battlefield movement.
- Environmental healing pickups and reconstruction shrines.
- Encounter rewards, shops and transition choices.
- Recovery-focused upgrades and Last Rites.

Healing quantities, pickup drop rates, integrity capacity and whether any limited on-hit recovery exists are balance decisions. Avoid passive regeneration or guaranteed enemy drops that trivialize combat unless a specific tested build requires them.

### 6.2 Hit and feedback rules (working design)

Attacks have readable wind-up, active and recovery windows where appropriate, and should communicate hits through animation, audio and visual effects. Players should be able to evade telegraphed damage through appropriate movement. Blocking and parrying belong to weapon-specific movesets or a secondary utility weapon, not a universally available defense. Avoid arbitrary momentum cancellation, unclear hits, unavoidable damage, and health-only enemy scaling.

## 7. Weapons and loadout

**Confirmed:** choose one core weapon and one initial secondary weapon before a run; the secondary may be replaced later. Secondary choices include smaller offensive weapons and utilities. The longsword is the first playable core weapon. The hand crossbow and throwing daggers are the initial secondary weapons.

### 7.1 Core weapon concepts

The following roster and movesets are working concepts, not an approved final content list beyond the longsword.

| Core weapon | Identity | Primary attack | Special / defense concept |
|---|---|---|---|
| Longsword | Balanced, mobile melee | Chained slashes | Lunging thrust; timed parry |
| Scythe | Crowd control | Broad sweeping attacks | Spinning cleave; movement-based defense |
| Warhammer | Heavy impact | Weighted overhead strikes | Ground slam; braced guard |
| Twin Daggers | Speed and precision | Rapid alternating attacks | Rushing attack; evasion |
| Crossbow | Ranged precision | Single-bolt attacks | Charged or specialized shot |
| Necromancer's Staff | Magic and battlefield control | Necromantic projectiles | Area spell; temporary ward |

Weapons should change how the player approaches encounters, not solely base damage. The initial prototype implements the longsword only; other weapons follow once the framework is proven. Each weapon's available moves, recovery windows, resource requirements, animations and movement interactions are defined and balanced individually.

### 7.2 Secondary weapon concepts

| Secondary weapon | Role | Status |
|---|---|---|
| Hand crossbow | Ranged single-target pressure | Confirmed initial content |
| Throwing daggers | Quick mobile ranged attacks | Confirmed initial content |
| Buckler | Portable defensive utility | Proposed later |
| Cursed lantern | Area damage or magical utility | Proposed later |
| Necromantic focus | Specialized spell | Proposed later |
| Throwing axe | Heavy ranged impact | Proposed later |

A secondary should complement rather than replace the core weapon's identity. A quick-access input is preferred over a lengthy swap animation; exact switching, resource costs and cooldowns are open. Initial secondary selection is available at run start; loot and safe locations may provide replacements.

## 8. Last Rites — signature mechanic

**Confirmed:** Last Rites are optional risk-versus-reward bargains, distinct from ordinary upgrades. Each area contains one guaranteed altar and may contain rare hidden altars. The player may accept at most **one rite per area**, for a maximum of three active rites in a standard three-area run. Hidden altars provide alternative offerings, not additional accepted rites for that area.

Ritual sites allow temporary changes to the magical forces sustaining the skeleton. They grant a powerful effect with a corresponding liability. They modify his physical existence, not the underlying spell that prevents final death.

### 8.1 Rules (working implementation detail)

- Show the full benefit and cost before confirmation; declining is always allowed.
- A rite persists for the remainder of the run and is not normally removable.
- Rites accepted in prior areas remain active as subsequent areas are explored.
- The per-area limit applies across all altars, whether guaranteed or hidden.
- Additional rites may be unlocked permanently, entering the future offering pool.
- Rites must not make a mandatory route, boss or accepted weapon build impossible to complete.
- Any drawback that changes future encounter generation must be clearly described and applied consistently, without retroactively altering completed encounters.

Altar placement and offering rules should let hidden altars create meaningful choices: for example, a player may defer the guaranteed offering to search for an alternative. Once a rite has been accepted in that area, further altars are non-accepting. An optional consolation reward or preview after the limit is reached is an open design question.

### 8.2 Candidate rites (illustrative, not balanced)

| Rite | Benefit | Cost |
|---|---|---|
| Fragility | Increased movement acceleration | Reduced maximum integrity |
| Hunger | More effective combat recovery | Reduced environmental healing |
| Ruin | Heavy attacks gain explosive area damage | Longer heavy-attack recovery |
| Greed | Improved reward rarity | Additional elite encounters may appear |
| Haste | Additional dash charges | Slower dash charge regeneration |

Exact values, offering counts, rarity weights, eligibility and compatibility rules are to be tested. The graveyard vertical slice should include 3–5 distinct rite definitions, with a clearly enforced per-area limit.

## 9. Temporary upgrades and builds

**Confirmed:** upgrades come from a combination of encounter rewards and environmental loot; ordinary upgrades have rarity tiers, while cursed Last Rites are separate; some upgrades stack and other effects are unique.

The working rarity structure is Common, Uncommon, Rare and Legendary. Rarity should reflect effect complexity, strength or scarcity, not be a guarantee that a particular upgrade is always better for every build. Stacks must have explicit caps and rules. Unique effects must not reappear as wasted duplicate selections. Upgrades should work with the active weapon or clearly communicate their eligibility.

### 9.1 Upgrade families and examples

| Family | Candidate effect |
|---|---|
| Movement | Gravewind: successful dashes leave a damaging spectral trail |
| Combat | Death From Above: aerial landing attacks benefit from downward velocity |
| Mobility / combat | Bonerush: consecutive kills temporarily increase movement speed |
| Weapon | Spectral Edge: sliding attacks release a short-range wave |
| Necromancy | Ossuary: defeated enemies release bone projectiles |
| Necromancy | Grasping Dead: attacks may summon skeletal hands beneath enemies |
| Defense | Unyielding: a successful parry restores a small amount of integrity |
| Armor interaction | Fracture: repeated strikes weaken an enemy's armor |
| Utility | Loot or recovery modifiers suited to distinct playstyles |

These are proposals for original upgrade effects. Weapon-specific and universal upgrade pools should support diverse builds, with eligibility rules so upgrades are not offered to weapons incapable of using them. Example builds include a momentum-focused dagger build, a stagger-heavy warhammer build and a recovery/parry-focused longsword build.

The exact reward selection interface, weights, rerolls, stacking caps, stat formulae, proc chances and availability are open balancing decisions.

## 10. World structure and procedural generation

**Confirmed:** the graveyard, town and castle are distinct sequential areas. Each is made from connected modular environments with multiple interconnected routes converging at its boss. Encounters include mandatory fights and optional fights. Required barriers mix magical and environmental mechanisms according to the setting. Exploration rewards include upgrades, healing, currency and unlockable discoveries. A minimal map exposes discovered sections, not the complete unexplored layout.

### 10.1 Authored modules

Use handcrafted modular environments, rather than completely random geometry, so movement spaces and encounters can be curated and tested. A module specifies compatible connections, traversal geometry, encounter and loot placement, and any required navigation or gate behavior.

Conceptual module types:

- Entrance and exit, connecting pathways and junctions.
- Open combat zones and sealed combat arenas.
- Optional elite encounters.
- Optional traversal challenges and secret locations.
- Recovery sites, treasure and ritual altars.
- Major landmarks and a boss arena.

```mermaid
flowchart TD
    A[Area entrance] --> B[Early encounter]
    B --> C[Crossroads]
    C --> D[Standard route]
    C --> E[Optional elite or traversal route]
    C --> F[Exploration route]
    D --> G[Convergence]
    E --> G
    F --> G
    E --> H[Optional loot or hidden altar]
    H --> G
    G --> I[Guaranteed ritual opportunity if not visited]
    I --> J[Area boss]
```

This diagram is one illustrative topology. The generator is not constrained to exactly three branches or this ordering. Guaranteed altars may appear in different valid positions.

### 10.2 Variation and validation

Randomize module selection, order, compatible connections, environment variants, encounter compositions, loot, ritual offerings and optional challenges. Keep the thematic sequence and major required objectives consistent. The initial area boss is fixed until alternatives are unlocked. The generator must validate a basic-movement route from entrance to boss and prevent overlapping geometry, inaccessible required rewards, impossible encounter spawns, sealed exits with no completion condition and incompatible connections. Optional branches can demand advanced movement, never the progression-critical path.

Record the run seed and generator/content version for reproduction of layouts and authored random selections with compatible versions. Do not promise bit-for-bit reproducibility of physics or player timing. The generation strategy, streaming approach, navigation implementation and graph schema belong in the technical architecture document.

### 10.3 Difficulty and pace

**Confirmed:** baseline difficulty is fixed by area/encounter, not continuously increased according to time spent exploring. Last Rites can optionally introduce more difficult encounters. Later postgame modifiers are opt-in. As areas progress, add enemy behavior variety, positioning, hazards and mixed enemy roles rather than only higher health/damage.

| Area | Target time | Required combat encounters (target) | Optional encounters (target) | Guaranteed altar | Boss |
|---|---:|---:|---:|---:|---:|
| Graveyard | 11 min | 3–4 | 1–3 | 1 | 1 |
| Town | 13 min | 4–5 | 2–4 | 1 | 1 |
| Castle | 16 min | 4–6 | 2–4 | 1 | 1 |

The illustrative 40-minute pacing includes exploration, combat, upgrades, transitions and bosses. The full target is 30–45 minutes for a successful attempt; optional routes and player skill will vary duration. All encounter counts must be tuned in playtesting.

## 11. The three areas

Area order, distinctive terrain and area-specific enemies are confirmed. The named enemy archetypes, landmarks and bosses below are working content concepts; they may be refined or replaced during design and playtesting. Initial boss encounters are fixed per area. Alternatives are unlocked later and selected according to eligibility rules still to be designed.

### 11.1 Act I — The Graveyard

**Purpose:** establish the protagonist's predicament, teach movement and basic combat, then escape the cemetery toward the town. Working narrative: the kingdom has quarantined the graveyard after the necromancer's capture; the graveyard contains both feral undead and living officials.

**Terrain:** tombstones, burial grounds, mausoleums, catacombs, twisted trees, inclines, ruined chapels and crypt entrances. Wide paths and well-telegraphed enemies introduce the combat loop; optional elevated routes and gaps teach movement skills. The lighting palette is moonlit blue-gray, muted green and supernatural accents.

| Proposed enemy | Function |
|---|---|
| Gravekeeper | Basic telegraphed melee and pursuit |
| Bonecrawler | Quick, mobile threat that discourages remaining stationary |
| Gravewatcher | Ranged pressure and target prioritization |
| Tombguard | Armored elite, tests opening creation and stagger |
| Bellkeeper | Support enemy that empowers or summons other enemies |

**Initial boss concept — Warden of the Graves:** a powerful figure enforcing the isolation of the cemetery. Broad melee sweeps, visible ground shockwaves, charges and later enemy reinforcements test dodging, jumping, redirecting momentum and exploiting recovery windows. A boss can alter arena routes, but must always leave viable paths. This is the initial boss concept for the vertical slice, not a final approved model or moveset.

### 11.2 Act II — The Town

**Purpose:** enter a settlement under lockdown, discover the kingdom's response to necromancy, and reach the castle defenses. The challenge grows through coordinated enemy roles and layered terrain.

**Terrain:** markets, narrow cobblestone streets, interconnected rooftops, residential buildings, guard checkpoints, blacksmith courtyard, abandoned tavern, sewer passages and cathedral grounds. Warm lanterns contrast with cool shadows. Ground routes remain accessible; elevated routes offer time savings, secrets and rewards for skilled movement.

| Proposed enemy | Function |
|---|---|
| Town Guard | Coordinated sword-and-shield combat |
| Pikeman | Long-reach pressure and directional denial |
| Rooftop Hunter | Elevated ranged threat |
| Hound | Swift pursuit, favors constant repositioning |
| Inquisitor | Anti-necromantic spells and area denial |
| Guard Captain | Elite coordination and support |

**Initial boss concept — Grand Inquisitor:** the authority charged with eliminating necromancy. Uses readable ranged magical effects, delayed hazardous zones, guard support and vulnerable windows. The encounter tests battlefield awareness, direct movement, optional vertical routes and threat prioritization.

### 11.3 Act III — The Castle

**Purpose:** confront the kingdom's most powerful defenses, reach the imprisoned necromancer and resolve the narrative. The player brings their accumulated temporary build and potentially up to three accepted rites.

**Terrain:** ramparts, barracks, armory, guard towers, royal gardens, grand halls, treasury, sorcerer's chamber, execution courtyard and prison. Dark stone and muted royal colors give the area a more oppressive tone. Large arenas alternate with interiors, vertical connections and distinct hazard types.

| Proposed enemy | Function |
|---|---|
| Royal Knight | Heavier defense and deliberate melee attacks |
| Royal Marksman | Precise ranged pressure |
| Executioner | Heavy impact and area attacks |
| Court Sorcerer | Magic and battlefield control |
| Animated Sentinel | Enchanted construct with distinct vulnerabilities |
| Royal Champion | Elite advanced moveset |

**Initial final boss concept — King's Executioner:** a guardian of the imprisoned necromancer. Pursuit, powerful telegraphed sweeps, vertical challenges and escalating phases test the player's movement mastery and build. Defeating this boss enables access to the necromancer. The irony is that a character tasked with executing others stands in the way of a skeleton who wants to be allowed to die. Detailed story role and final boss identity remain open.

## 12. Sanctuary and area transitions

**Confirmed:** the apprentice repeatedly summons the skeleton at the graveyard spawn; the sanctuary visually expands and improves as progression is made. Optional sanctuary training is available, with contextual guidance during the first run. Safe transition locations between areas provide one free choice between healing and upgrades plus optional purchases.

### 12.1 Permanent sanctuary (working layout)

A compact, authored crypt or mausoleum acts as the hub rather than another generated area. Candidate stations:

| Station | Function |
|---|---|
| Summoning circle | Reconstruction after failure |
| Apprentice's study | Dialogue, milestones and unlocks |
| Armory | Choose available core and secondary weapons |
| Ritual altar | Discover and unlock additional Last Rites |
| Training yard | Practice movement, attacks, defense and secondary usage |
| Journal / trophies | Review lore, discoveries, milestones and run history |
| Exit | Begin a new attempt |

Visual growth reflects unlocked weapons, rituals and discoveries; do not require routine maintenance chores. Functional expansion or decoration options beyond the visible progression are not part of the initial vertical slice. The hub should allow players to begin another attempt quickly.

### 12.2 Safe locations between acts

Upon completing the graveyard or town boss, the player enters an authored safe location before proceeding. Temporary upgrades, accepted rites, currencies and structural integrity carry forward. The player receives a **single free choice** between recovery and upgrade options. Additional offers may cost Kingdom Coin, including healing, upgrades or a replacement secondary weapon. These locations also allow suspending the current run. No guaranteed full heal is required.

Candidate options: Reconstruct (healing), Reinforce (weapon upgrade), Invigorate (passive upgrade). Exact reward sizes and shop inventories remain open. Avoid imposing mandatory backtracking or consuming excessive time between areas.

## 13. Economy and permanent progression

**Confirmed:** permanent progression uses Soul Fragments and run-specific purchases use Kingdom Coin. Weapon milestones unlock weapons for purchase. Permanent progression primarily expands gameplay choices rather than dramatically increasing base power.

| Currency | Sources (working design) | Use | Persistence |
|---|---|---|---|
| Soul Fragments | Encounters, bosses, challenge milestones, discoveries | Unlock eligible weapons, secondary options, rites and other permanent options through the apprentice | Retained after failure and victory |
| Kingdom Coin | Run loot, encounters and exploration | In-run purchases, healing, equipment and temporary rewards | Reset when an attempt ends |

Soul Fragments are distinct from health-restoring bone fragments. Milestone completion makes a weapon eligible for purchase, but does not purchase it automatically. Starting equipment is available without forcing a grind. Permanent progression should not be required to make the initial build capable of completing a standard run, assuming sufficient player skill.

Working achievement examples: defeat the graveyard boss to make the scythe eligible; complete advanced traversal challenges to make twin daggers eligible; defeat elite armored enemies to make the warhammer eligible; reach the town to make the crossbow eligible; discover a forbidden relic to make the staff eligible. These examples are not fixed. Costs, required counts, reward rates, refund behavior and persistence timing for newly earned currency must be balanced and specified before implementation.

Permanent unlocks may also expand the pool of ordinary upgrades, Last Rites, alternate bosses, encounter variations and discoveries. Sanctuary growth visually reflects progress. Optional cosmetic and mastery content can follow the baseline game.

## 14. Narrative and characters

### 14.1 Confirmed premise

- The necromancer discovers a spell granting immortality to one minion shortly before the kingdom captures him.
- The chosen skeleton is unhappy with immortality. His quest is to free the necromancer from the castle so the creator can remove the spell.
- The apprentice assists the skeleton and summons him back after each failed attempt.
- The protagonist occasionally speaks with dry and sarcastic remarks; the broader setting remains dark fantasy.
- Characters remember previous attempts. Environment and encounter resets are a gameplay convention rather than a required literal time loop.
- The rescued necromancer's encounter ultimately permits the player to choose the skeleton's fate; additional endings are discoverable.

### 14.2 Character direction (working portrayal)

| Character | Motivation and role |
|---|---|
| The Skeleton | Exhausted, practical and occasionally sarcastic; wants the freedom to rest. The playable character's magical body can be reconstructed despite collapse. He works with the apprentice to achieve his objective. |
| The Apprentice | Wants their captured mentor returned; can reconstruct the skeleton but cannot independently undo the original spell. Supports unlocks, sanctuary growth, tutorials and milestone-based dialogue. |
| The Necromancer | Creator of the unique spell, imprisoned in the castle; reason for granting immortality to this particular skeleton is a potential mystery. Ultimate motivations are open. |
| The Kingdom | Authority that captured the necromancer and opposes necromancy. Its exact ruler, motivations, factions and political history remain open. |

The shared goal and differing motivations create an ongoing relationship rather than a repeating exposition scene. Dialogue should be brief enough not to interrupt the fast gameplay loop. Story beats are delivered through new hub conversations, environmental discoveries and major milestones.

Sample tone (illustrative original dialogue):

> Apprentice: You're back!  
> Skeleton: Observant as ever.  
> Apprentice: How did you die this time?  
> Skeleton: Apparently, not well enough.

### 14.3 Narrative progression and ending

Working milestones: introduction and first summoning, first failed run, graveyard boss victory, first town arrival, first castle arrival, rescue of the necromancer and a fate-defining decision. Additional lore and endings may reveal motives or consequences. The first successful rescue must deliver meaningful narrative progress; avoid merely moving the goalpost without payoff. Characters remember achievements when the world configuration resets.

The confirmed resolution direction is player choice with additional discoverable endings. Exact ending conditions, dialogue, names and consequences are still open and should be defined in a narrative design pass. Selecting an ending must preserve the player's game access, unlocks and options to continue playing.

## 15. Endgame and replayability

**Confirmed:** postgame challenge difficulty is optional, not automatically increased after success. Alternative bosses are unlocked after the initial fixed boss framework is in place. Additional endings encourage exploration and experimentation.

Candidate endgame expansions: optional challenge modifiers, alternative boss encounters, advanced enemy variants, extra rites, weapon mastery milestones, seeded challenge attempts, new modular environments and further story discoveries. The first full release should contain the three core areas before adding new biomes. The postgame is not required for the first graveyard vertical slice.

## 16. Art direction and user interface

**Confirmed:** hybrid PS1-inspired low-poly art with configurable retro effects. Maintain original aesthetics, models and interface design; preserve readable gameplay with smooth controls and contemporary conveniences.

### 16.1 Visual principles

- Low-poly silhouettes and low-resolution textures communicate the retro identity.
- Retro effects such as jitter, texture distortion, pixelation or render scaling can be configured; they must not obscure controls, enemies, routes or critical information.
- Distinct thematic palettes and materials define the graveyard, town, castle and sanctuary.
- Visible and differentiated enemy telegraphs, projectiles, recovery items, interactive surfaces and hazards must take precedence over atmospheric darkness.
- Keep the 3D world deliberately stylized while keeping UI text readable and crisp.

### 16.2 Suggested palette direction (not locked)

| Area | Color direction | Candidate palette |
|---|---|---|
| Sanctuary | Muted warm stone and green necromancy | #202922, #465345, #708B6A, #B4CE94, #C9A67B |
| Graveyard | Cool stone, muted green and moonlight | #151B23, #39454C, #64716B, #859695, #759D79 |
| Town | Warm lanterns and brown stone/wood | #292322, #51423C, #78604C, #B58A5A, #CB954E |
| Castle | Dark stone and muted royal red/gold | #1A191D, #3B3C42, #66646A, #753C3B, #B9A16D |

### 16.3 Player view and animation priorities

Working approach: first-person skeletal hands/forearms, core weapon and secondary weapon with responsive weapon-specific attacks, defense, equip, dash, slide, movement idle and damage feedback. Full-body animation, reflective views and additional cosmetic variants are deferred until the first-person experience is established. Use graybox placeholders for early implementation rather than waiting for polished artwork.

### 16.4 HUD and menus

The HUD should show structural integrity, relevant ability or dash availability, equipped weapon information, active Last Rites and a minimal discovered-section map without crowding the first-person view. A separate build overview can list upgrades, stacks, rite benefits/costs, weapon statistics, currencies, area progress and run seed. Last Rites offers show clear positive and negative effects, with explicit accept and decline actions. Provide pause, settings, loadout selection, permanent unlocks, and end-of-run summaries as systems mature.

## 17. Audio and music

**Confirmed:** original music combines gothic medieval atmosphere with aggressive electronic percussion during combat. Sound and music must have an original or appropriately licensed asset pipeline.

Working musical direction: sparse melancholic dungeon-synth or medieval-inspired ambience in the sanctuary and exploration; rhythmic percussion layers enter combat; the town adds aggressive industrial/electronic rhythm; the castle uses heavier gothic textures; area bosses have distinct musical identities. Dynamic transitions are a desirable later feature rather than a prerequisite for the movement prototype.

Prioritize feedback for weapon swings and hits, successful parries, enemy warnings, movement and landings, dash availability, integrity changes, loot, rite activation and reconstruction. Differentiate important warnings without requiring music or audio to complete the game. Provide independent music, effects and dialogue volume controls and subtitles or text for narrative dialogue.

## 18. Accessibility, settings and input

**Confirmed:** Windows and Linux are the initial target platforms; implement controller support after the initial combat prototype. Tutorial is optional in the sanctuary, with contextual guidance during the first run.

Working settings baseline:

- Fully rebindable input; mouse sensitivity; configurable field of view.
- Camera shake, head bob, motion blur and speed-effect controls.
- Configurable retro effects, resolution/render scaling and performance presets.
- Independent audio volume controls and subtitles.
- HUD scale, crosshair options and critical cues that do not rely on color alone.
- Pause and settings menus accessible during offline play.
- Basic movement taught by contextual prompts; advanced techniques taught in optional practice challenges.

Validate these settings during relevant phase gates rather than treating accessibility as an end-of-project visual polish task. Exact FOV ranges, bindings, controller layout, aim assistance and graphics presets remain open.

## 19. Save and persistence

**Confirmed:** suspend an in-progress run only at safe transition locations. The sanctuary is the permanent between-run state, not an arbitrary mid-run checkpoint. Resuming continues the existing attempt; a completed or failed run cannot be relaunched from its old suspend save to bypass consequences.

| Permanent profile | Suspended active run |
|---|---|
| Soul Fragments; milestones and unlocks; available rite and upgrade pools; sanctuary growth; ending flags; discoveries; run statistics; player settings | Run seed and compatible content version; area and safe location; equipped weapons; structural integrity; temporary upgrades and stacks; accepted rites and area counts; Kingdom Coin; relevant encounter and map state; pending transition choices and random state needed for consistent continuation |

Permanent progression persists independently of a suspended run. A save format should support versioning, validation and recoverable writes. The exact serialization format and corruption policy belong to the technical architecture. If the game closes outside a permitted suspension point, behavior (including whether the current attempt is forfeited or a clearly defined recovery rule applies) remains open and must be designed before release. Do not silently promise crash recovery or unlimited checkpoint reloads.

## 20. Technical targets and constraints

| Item | Direction |
|---|---|
| Engine | Godot 4.x; pin a stable version in Phase 0 |
| Language | Working recommendation: GDScript |
| Platforms | Windows and Linux (confirmed) |
| Mode | Working scope: offline single-player; no networking in the baseline |
| Rendering | Configurable retro effects and scalable rendering |
| Performance target | 60 FPS at a chosen resolution on a modest reference system; initial candidate 1080p with scaling |
| Asset interchange | Working recommendation: GLB/glTF and consistent scale/orientation conventions |
| Version control | Git/GitHub; staged, reviewable changes |

Actual minimum specifications, renderer, precise Godot version, graphics budgets and performance thresholds must be selected and measured. Maintain data-driven content definitions, reusable scenes/components, seeded generation, tunable movement parameters and separation of gameplay state from presentation. These are architectural intentions; scene structure, scripts, APIs and test harnesses are specified separately in `TECHNICAL_ARCHITECTURE.md`.

## 21. Delivery scope and milestones

The movement sandbox, combat sandbox and graveyard vertical slice are distinct milestones. Do not build the complete game in the first implementation prompt.

### 21.1 Milestone 1 — Movement sandbox

- Graybox test environment containing slopes, stairs, jumps, turns, platforms, walls, low clearances and an optional challenge route.
- First-person movement, acceleration, sprint, jump/hold-to-hop, air strafing, slide, dash and validated wall-jump behavior.
- Camera and input configuration; movement debug display (speed, grounded state and relevant timing/charge information).
- Tunable parameters and a reproducible way to test physics behavior.

**Exit gate:** movement is responsive, predictable, fun without enemies, and supports a meaningful novice-to-expert skill progression. The project owner playtests and approves the feel before broader development.

### 21.2 Milestone 2 — Combat sandbox

- Longsword primary attack, special movement attack and weapon-specific parry.
- Implement initial secondary weapon framework, beginning with one of hand crossbow or throwing daggers, then complete both for the vertical slice.
- Integrity, damage, recovery pickups, player collapse, enemy hit/death feedback and three basic enemy archetypes.
- Controlled arena with multiple simultaneous threats and existing movement systems.

**Exit gate:** combat and traversal work together, input is responsive, enemy attacks are readable, and encounters can be completed by movement and weapon mastery. No procedural generation is required to prove this gate.

### 21.3 Milestone 3 — Graveyard vertical slice

- Compact sanctuary and loadout selection; optional training and first-run contextual guidance.
- Seeded connected graveyard modules with mandatory and optional encounters, loot and discoverable map.
- One core weapon, both initial secondary weapons, ordinary upgrades, guaranteed and rare hidden altar logic with one accepted rite per area.
- Graveyard boss, safe transition prototype, permanent progression, run failure/reconstruction and appropriate persistence.
- Cohesive provisional retro art, original/licensed audio and essential settings.

**Exit gate:** the player can begin, complete or fail a complete graveyard attempt, start a new attempt with meaningful variation, keep permanent progress and understand Last Rites choices. Generation validity, movement, combat and saves are tested. The vertical slice demonstrates the repeatable loop before expanding the game.

### 21.4 Working content budget (targets, not commitments)

| Content | Graveyard vertical slice | Full game target / concept |
|---|---:|---:|
| Main areas | 1 | 3 (confirmed) |
| Core weapons | 1 (longsword) | 6 proposed |
| Secondary weapons | 2 (hand crossbow, throwing daggers) | 6 proposed |
| Standard enemy types | 3 | 12–18 proposed |
| Initial bosses | 1 | 3, one per area (confirmed); alternatives later |
| Ordinary upgrade effects | About 10 | 40+ proposed |
| Last Rites definitions | 3–5 | 15+ proposed |
| Environment modules | 6–10 | 30+ proposed |
| Target successful duration | 8–12 minutes | 30–45 minutes (confirmed target) |

Defer additional biomes, large weapon rosters, extensive cosmetics, advanced narrative branches, alternative bosses, fully dynamic music and broad postgame systems until the core vertical slice is proven. These are intended expansions, not obligations for the first build.

## 22. Development roadmap summary

| Phase | Scope | Representative acceptance gate |
|---:|---|---|
| 0 | Project foundation, repository, engine version, architecture and conventions | Project opens, runs, and has documented scope, settings and test instructions |
| 1 | First-person movement sandbox | Approved responsive movement and robust obstacle-course traversal |
| 2 | Combat framework | Longsword, secondary, parry, health, hits and movement integrate reliably |
| 3 | Enemy framework | Reusable enemy behavior, readable attacks and controlled encounter tests |
| 4 | Procedural generation | Seeded valid graph, module placement, mandatory/optional routes and map discovery |
| 5 | Run progression | Upgrades and stacks, loot, currency, rite limits and run lifecycle verified |
| 6 | Sanctuary and persistence | Loadout, milestone/purchase unlocks, failed-run reconstruction and save policies |
| 7 | Complete graveyard vertical slice | Repeatable end-to-end playable first area with boss and cohesive presentation |
| 8 | Town expansion | Second area, distinctive encounters and transition loop |
| 9 | Castle and story | Third area, final boss, rescue and player choice of outcome |
| 10 | Polish and expansion | Additional content, alternate bosses, optional challenges, controller, accessibility, balancing and profiling |

Controller support is scheduled to start after Phase 2's combat prototype (not only Phase 10); Phase 10 completes cross-device and release polish. Phase gates and testing details are to be expanded in `DEVELOPMENT_ROADMAP.md`. Each Codex task should implement a bounded phase, run the relevant tests and report limitations before starting unrelated work.

## 23. Open decisions and assumptions register

The baseline is complete enough to begin foundation and movement work. The following remain deliberately open or provisional.

| Topic | What must be determined |
|---|---|
| Technical setup | Exact Godot version, renderer, reference hardware, minimum specifications, architecture and export pipeline |
| Movement balance | Acceleration, friction, speed limits, jump/dash timing, wall-jump/mantle details, collision handling and final bindings |
| Combat balance | Integrity scale, hit windows, recovery, parry rules, resource mechanics, enemy damage and boss behavior |
| Weapon content | Full roster beyond the starting longsword; secondary switch/use and ammunition or cooldown behavior |
| Last Rites balance | Offering count, exact positive/negative effects, compatibility, hidden altar behavior after the per-area limit |
| Upgrade balance | Rarity weights, stack caps, proc rules, reward selection and reroll availability |
| Economy | Currency drop amounts, prices, specific unlock milestones, reward persistence and shop inventories |
| Procedural generation | Module dimensions/connection schema, route density, encounter budgets and stable seed/version strategy |
| Narrative | Names, lore of the kingdom and creator, exact character arcs, boss identity and all ending conditions |
| Progression | Specific rewards and alternative boss unlock criteria; postgame challenge selection |
| Persistence | Safe-transition suspension details, data schema, handling unexpected shutdown outside safe locations and migrations |
| Presentation | Final character models, palette values, assets, UI layout, sound implementation and original music production |
| Release scope | Validated content counts, real performance targets, supported hardware and release timeline |

## 24. Decision traceability — owner-approved baseline

This section provides an explicit checklist of the selected answers from all design workshops. Provisional mechanics and balancing values elsewhere do not override this register.

### Workshop 1 — core gameplay

- Fast and aggressive combat.
- Momentum-heavy movement with bunny hopping.
- Connected modular environments with encounter zones.
- Successful full-run target of 30–45 minutes.
- Both combat-based recovery and environmental healing.
- Permanent progression primarily unlocks and expanded gameplay options.
- Dark fantasy with dry humor.
- Signature mechanic selected in the next workshop.

### Workshop 2 — mechanics

- Last Rites as the signature risk-versus-reward mechanic.
- One selected core weapon and additional secondary slot.
- Movement-based defense plus weapon-specific blocking or parrying.
- Mixture of mandatory and optional encounters.
- Hold jump for automatic hops; timing and strafing optimize speed.
- Upgrades from encounter rewards and environmental loot.
- Optional advanced traversal challenges with valuable rewards.

### Workshop 3 — combat and progression details

- One guaranteed altar per area, with rare hidden altars.
- Maximum of one accepted rite per area.
- Secondary weapons include utility and smaller offensive options.
- Choose a starting secondary and optionally replace it later.
- Traditional upgrade rarity tiers and separate cursed Last Rites.
- Some upgrades stack and others are unique.
- Initial fixed boss per area, with alternatives unlocked later.
- Longsword as first playable core weapon.

### Workshop 4 — world design

- Interconnected routes converge at the boss.
- Mandatory encounters use magical or environmental gates depending on setting.
- Dedicated safe transition locations between areas with recovery or upgrades.
- Minimal map reveals discovered sections.
- Failed optional traversal challenges lose the reward opportunity without further punishment.
- Fixed area-based difficulty with optional increases from Last Rites.
- Exploration rewards include upgrades, healing, currency and unlockable discoveries.

### Workshop 5 — narrative and economy

- Permanent Soul Fragments and run-specific Kingdom Coin.
- Complete milestones to unlock weapons for purchase.
- Sanctuary visually grows with progression.
- Safe transitions provide one free healing or upgrade choice plus optional purchases.
- Skeleton occasionally speaks in a dry, sarcastic voice.
- Characters remember prior attempts; environment resets are a gameplay convention.
- Player chooses the skeleton's ultimate fate; additional endings discoverable.
- Optional postgame difficulty modifiers and challenges.

### Workshop 6 — presentation and delivery

- Configurable hybrid PS1-inspired retro rendering.
- Gothic medieval atmosphere with aggressive electronic percussion in combat music.
- Windows and Linux initial platform targets.
- Controller support after initial combat prototype.
- Save and suspend at safe transition locations only.
- Hand crossbow and throwing daggers as initial secondary weapons.
- Optional sanctuary training plus contextual first-run guidance.

## 25. Related documents and change control

This is the source of truth for design intent. The following are planned companion documents, not implied existing files:

- `TECHNICAL_ARCHITECTURE.md` — Godot scenes, component boundaries, data definitions, deterministic generation, save contracts and testing architecture.
- `DEVELOPMENT_ROADMAP.md` — phased deliverables, detailed acceptance criteria, risks and test plans.
- `AGENTS.md` — repository-specific instructions for Codex, scope discipline, conventions and validation requirements.

For new implementation requests, consult this baseline, identify the active phase, preserve confirmed decisions and label any unapproved alternatives. Document design changes explicitly. Test results and player feedback should drive balancing revisions, rather than silently replacing the agreed game direction.

**End of Game Design Document v1.0.**
