# Historical handoff snapshots

The [v2 handoff guide](../architecture/design-data-architecture.md) describes shared kits, timeline queries, source coverage and the change to field authority references.

**Routine entry point:** [START-HERE](START-HERE.md). This file preserves chronological session evidence. Older “current checkpoint” and “current override” labels below describe their recorded moment, not a precedence rule. Use the generated entity index and applicable scoped approval records for present work.

The source-only family views are generated from `Shared/source-only-families.json` and the source ancestry. Use the [architecture guide](../architecture/design-data-architecture.md) for compact class queries and [the source evidence note](../research/c6-rank-table-evidence.md) for the unresolved skill 1048 table. Decision 305 confirms the Dark Fighter starter bindings that decision 239 left open.


**Architecture continuation, 21 December 2026:** the navigation and consistency foundation is in place. The first shared resolver extraction is now `tools/design/design_resolver.py`; the wiki delegates data composition to `resolve_design(repository_root)`. Exact output parity with the prior wiki builder was verified for all 89 source classes, including 38 reviewed classes. Decision 193 is now an intentional resolved-design correction: Deflect Arrow occupies auxiliary 3 only in Human Knight classes 4/5/6/90/91, with a selected-ancestor talent gate; the previously rendered non-Human source-ID bindings were removed. Stage 2 remains partial: the Archer post-inheritance composition is now isolated in `apply_shared_archer_design(...)`; a non-wiki class query uses the same resolved records and matches the wiki consumer for all 89 classes. Its provenance is record-level and explicitly does not claim field-level approval resolution. The clause indexes now cover Archer approvals 299–303, Aura/self-buff approvals 202/203/292/303, Reflect Damage active-slot approval 190, Focus Chance active/input approvals 191/275, and Deflect Arrow active-buff approval 193: 18 clauses across 22 target records. Hawk Eye approvals 192/275 are not projected onto active slots because decision 302 converts the selected talent to a passive and supersedes the old slot assignment. The validator checks decision headings, JSON Pointers, declared scope and overlap; regression tests prove that an overlapping field/scope is rejected while disjoint skill scopes coexist. Each clause now declares `resolvedOutputs` with source skill IDs and an allowed resolved JSON Pointer pattern. Class queries attach references only when class scope, source identity and output pointer match; applicable clauses without direct projections appear separately with a reason, including conditional Judgment composition under decision 194 and selected Esprit contributions under decisions 195/291. These mappings remain validated projections, not complete authority proof. A separate pull-request validation workflow now runs the design checks and wiki UI suite without deploying Pages. Coverage is not universal, and the resolved class fields do not yet carry complete clause provenance. Next migrate another approved family using this mapping contract; preserve the current 89-class parity and avoid new gameplay decisions. Do not add gameplay grants, retune values or touch Unity in this architecture step. See the [architecture plan](../architecture/design-data-architecture.md) and [consistency audit](../architecture/2026-12-21-consistency-audit.md).

**Architecture continuation, 22 December 2026:** the shared class resolver and versioned design contract remain the active migration foundation. Approval coverage now includes 96 clauses across 108 targets and projects 2,080/2,235 resolved fields (93.1%) across 89 classes. Explicit mappings added this session cover reviewed Knight, Rogue, Archer, Warlord, Bladedancer and Spectral Dancer talent offers, including the later retirement of Phantom Ranger Critical Power under decision 291. Remaining unprojected fields are 77 natural passive pointers, 78 active slot pointers and no talent pointers. Those counts are not approval status: migrate only where explicit decision scope and target evidence exist. Stage 3 is still incomplete; continue with remaining field families, overlay schemas and implementation-contract readiness. Runtime export remains blocked until authority coverage and runtime mapping/validation criteria are met.

**Current override #294:** Only Gladiator/Duelist can choose Light or Heavy. Former dual-permission classes are Light-only; existing Heavy-only tanks remain Heavy-only. See Shared/global-design-rules.json#rules.armorEligibility for the canonical current rule, including Dreadnought talent eligibility. Historical gear rows remain source evidence.

**Current override #293:** Human Knight keeps Power Strike Q (Sword/Blunt), Aggression W, Shield Stun E; Paladin retains those and uses Holy Blessing/Sacrifice on D tap/hold. Dark Avenger and third jobs retain their existing full kits. See [Decision 293](../history/decisions.md). Historical rows below do not supersede this overlay.

**Current checkpoint (#292):** shared self-buff family audit and suppression policy documented; 27 reviewed class records, source-only coverage for the rest. Next: review unapproved class branches (especially actual support providers, their eligibility and numerical tuning) against the global family contract; then hand off to the implementation agent separately. The wiki is a design view, not a playable export. Historical Unity instructions below are retained only for context.


**Current checkpoint (decisions 285–291):** all reviewed pair migrations and two cAtkAdd family conflicts resolved; consolidated passive magnitudes approved. Shared JSON and audit regenerated. Historical proposals below are superseded. Next: full future-tree audit (Elf/Orc) or dedicated ultimate review per owner direction; playable Unity generator/runtime and gameplay balance remain pending.

## Current fighter implementation

Read decisions 98–115 alongside the earlier Human and Dark Fighter specifications. Both trees have generated class kits, equipment, passive gates and talents. All C/B/A weapons and shields are confirmed. Edit the shared fighter catalog here and follow [the two generator checks](../../AGENTS.md). The Unity menu is **Interlude of the Storm → Fighter Workshop**.

Use **Catalog** to preview all 77 approved items on either model. It leaves class eligibility and the selected build intact. For example, the Warrior can retain a D-grade Claymore while awaiting transfer. Neither successor supports greatswords, so C through S greatswords are available for visual inspection only in these two trees.

The workshop compares builds and previews actions by button or keyboard. Tap and hold share a key. Holy Blessing allows self or ally, Sacrifice and Touch of Life require another ally, and party dances originate from the caster. The item compiler validates 103 base and shield modifiers across the 27 sets. The shared runtime handles legal progression, cast commitments, resource and cooldown state, team XP and effect eligibility. The roster clock advances recovery and respawn, reports completed Recalls and freezes on Core victory. Skill Mastery supports mutually exclusive shared cooldown resets and eligible self-buff duration increases. The map must still bind Recall input, report movement and apply the return position. Global balance, per-skill impact execution, authoritative match integration and map systems remain separate work. The original duel still has its own combat simulation. Keep original item numbers and skill costs distinct from future match tuning.


## 17 December 2026 · Interlude of the Storm

The owner delegated all decisions for the [Dark Fighter tree](../design/dark-fighter.md). Read decisions 94–97, the [two branches](../../DarkFighter) and the generated matrix before continuing. The four routes, their skills, inherited passives, talent options and six grades are defined. Tune numbers separately. The Unity workshop is a progression and presentation test. Combat integration and live match balance must be verified independently. The Human Fighter notes below retain the chronology of their earlier decisions. Later entries in the decision log govern where they conflict.

## Human Fighter history
As of 2026-12-16 the Human Fighter active kits and talent selections are approved; final inherited-passive and mechanical review remains open: 16 classes, 48 talent options across levels 5/15/25/35, active kits and passive inheritance. Duelist and Dreadnought directly approved; Phoenix Knight, Hell Knight, Adventurer and Sagittarius finalized under explicit delegation. Later owner approvals supersede earlier recovery gaps and Focus Attack talent. Do not reopen approved choices unless requested.

Read HUMAN-FIGHTER.md, PROGRESSION-TABLE.md, DECISION-LOG.md, DESIGN-PRINCIPLES.md, BALANCING.md and THIRD-JOB-REFERENCES.md. FIRST-JOB-RECOVERY.md is historical evidence, not an active backlog.

Owner-directed order: finish inherited-passive review and remaining qualitative mechanics one decision at a time; then define NG–S equipment catalogs and armor choices; then global mechanics (CP, XP, targeting/input UX and objectives). Human Mystic is explicitly suspended until these are complete. Numerical balance, retail provenance verification and implementation remain separate workstreams. No numeric tuning or implementation authorized by this pass. Preserve approved Focus Chance placement and Rapid Shot naming. Use original distinct assets and presentation.

Accuracy talent increases physical basic-attack accuracy with any compatible weapon; it does not modify skill-specific hit formulas. Persists through all Warrior descendants.

Battle Roar (Warrior, Warlord, Dreadnought): activation temporarily increases maximum HP and heals; healing can reach the temporary cap. On expiry restore normal maximum HP and clamp current HP to that cap without additional damage or removal of healing below the cap. Repeated activations do not stack maximum HP bonuses. Thrill Fight retains its activation trigger.

Sonic Charges: one shared expiration timer refreshed on successful charge generation or consumption; expiration clears all charges. Leaving combat does not immediately clear charges. Gladiator-to-Duelist evolution preserves charges; death clears them. Sonic Focus/Rage respect capacity. Timer duration, capacity and skill costs deferred to balance. This is approved MOBA behavior, not a claim of exact retail expiration semantics.

Provoke PvP vulnerability applies to polearm basic attacks and offensive polearm skills (Whirlwind, Thunder Storm, Shock Blast, Earthquake), from the caster or allied polearm users; not universal damage amplification. PvE aggro and Lionheart trigger unchanged.
Owner prefers radio choices for yes/no approvals.

Owner directive: Interlude mechanics are the default; adapt only for a demonstrated MOBA need. Polearm multi-target basic attacks must not receive an artificial secondary-target damage penalty: lower MOBA enemy density already reduces aggregate AoE output. Preserve original weapon/mastery behavior as baseline; verify geometry, target capacity and per-target combat formulas before implementation. Exact retail damage distribution remains unverified. References: https://l2interlude.com/en/skill/polearm-multi-attack/ ; https://linedia.com.ua/en/wiki/Polearm_Mastery_%28216%29 .

Shield Block: preserve Interlude baseline of automatic probabilistic directional frontal blocking, normal shield defense contribution and Perfect Block (near-zero damage). Shield Mastery and shield attributes follow original mechanics. Verify exact angle, probabilities, skill exceptions and modifiers against retail-era evidence; numerical tuning deferred.

Guard Stance: calculate damage against the protected ally normally, then redirect the approved fraction of post-mitigation damage to Knight without a second P.Def, M.Def, evasion or Shield Block calculation. Direct attacks retain normal defenses. Redirect fraction deferred.

Guard Stance overlap: multiple Knights may protect the same area; only the most effective eligible Guard Stance applies per incoming attack. Knights may protect other Knights. Redirected damage cannot be redirected again.

PvP Hate/Vengeance overlap: newest valid taunt replaces previous taunt per target, without adding durations. Sanctuary and Lionheart retain independent effect timers.

Tank death immediately ends its active PvP Hate/Vengeance taunts and restores target control. Sanctuary persists for its remaining independent duration. Phoenix Knight resurrection does not restore previous taunts.

Sanctuary is an enemy-bound debuff, not an aura: protects all allies regardless of distance from the applying Paladin/Phoenix Knight, excludes the applying tank, and retains its independent post-taunt duration.

Treasure Hunter, Adventurer, Hawkeye and Sagittarius may equip heavy armor without artificial penalties; Light Armor Mastery benefits are inactive while wearing heavy armor. Equipment attributes and loss of mastery define the tradeoff.

Esprit and Acrobatic Move require actual voluntary running displacement, including in combat; blocked movement and forced displacement do not qualify. Numerical activation timing deferred.

Snipe (Hawkeye/Sagittarius level 25 talent): supersedes the stationary passive design. Active bow-required skill on hold D, tap D remains Rapid Shot; independent cooldowns. Increases P.Atk, Accuracy, Critical Rate and Attack Range; mandatory immobility for full duration, no voluntary cancellation; attacks and skills permitted; dynamic range indicator. Duration, cooldown and magnitudes deferred. Original retail details still require source verification.

Vicious Stance: permanent passive talent without MP upkeep for Gladiator, Treasure Hunter, Hawkeye and descendants; increases physical basic-attack critical damage, not indiscriminate skill or dagger blow damage.

Focus Chance: permanent positional talent for Treasure Hunter/Adventurer; reduces frontal blow success, increases lateral success and increases rear success further. Does not modify basic attack critical chance or remove Backstab positional requirement. Exact angles and modifiers require original Interlude verification and numerical tuning.

Mirage: approved MOBA adaptation introduces per-attacker temporary Target Lockout on a successful Mirage proc. Clear target and interrupt automatic attack sequence; prevent manual and automatic reacquisition of Adventurer during lockout. Attacker can target others; Adventurer remains vulnerable to area damage. No invisibility, invulnerability or stun. Proc chance, duration, lockout and internal interval deferred; exact retail triggers unverified. This supersedes immediate reacquisition proposals.

Target Lockout is an approved global MOBA combat mechanic for target-removal skills (Trick, Bluff, Mirage, Shock Blast, Earthquake, Shield Slam). Clear affected target and temporarily prevent manual/automatic reacquisition of designated targets; movement, untargeted skills and other eligible targets remain available. Shared implementation; skill-specific scope and durations deferred. Not a stun or invulnerability.

Target Lockout execution semantics: interrupt automatic basic attacks and cancel in-preparation skills requiring the lost target. Already launched projectiles, untargeted area skills in preparation and applied periodic effects continue normally. Movement and other eligible targets remain available. Skill-specific additional interrupts (e.g. Shield Slam) remain independent.

Target Lockout scope: for Trick, Bluff, Mirage, Shield Slam, Shock Blast and Earthquake, each affected enemy is temporarily prevented from targeting only the character originating the effect. Other eligible targets remain available, including for area skills. Other skill effects remain independent.

Hate/Vengeance forced targeting overrides Target Lockout against the provoking tank during the taunt only. Lockout timer continues normally; any remaining lockout resumes restricting selection when taunt ends.

Lethal Strike: restore original Interlude probabilistic Half/Full Lethal as global mechanics, superseding low-HP bonus damage adaptations for Lethal Blow and Lethal Shot. No target HP threshold. Baseline PvP Half Lethal reduces CP to 1, Full Lethal reduces HP and CP to 1; PvE Half Lethal removes half current HP, Full Lethal may kill. Preserve original boss restrictions and skill-specific eligibility. Exact retail effects, proc rates, damage ordering and skill-specific availability require verification; numerical tuning and CP system pending.

Owner directive: no Combat Points (CP) system in the MOBA. PvP harassment is intentional core gameplay; no extra PvP-only protective resource. This resolves the prior CP dependency and supersedes all CP implementation proposals. CP-dependent effects of Half Lethal, Touch of Death and Master of Combat require explicit review; do not automatically convert CP effects to HP. Full Lethal HP behavior remains baseline pending verification.

Half Lethal: owner-approved CP-free MOBA adaptation removes half of the target's current HP on successful proc in both PvP and PvE. Supersedes PvP CP-only effect; preserve boss restrictions. Proc rates and damage ordering deferred. Other CP-dependent effects reviewed individually.

Full Lethal: approved CP-free mechanic sets PvP target HP to 1 and instantly kills eligible PvE monsters on successful probabilistic proc, regardless of current HP. Bosses immune to lethal effect. Skill eligibility, damage ordering and proc rates remain pending verification/tuning.

Touch of Death: remove only the CP component, without compensatory HP damage. Preserve caster HP cost, low-HP eligibility, buff removal, reduced healing received and reduced debuff resistance. Exact retail conditions and values remain pending verification/tuning.

Master of Combat: Duelist and Dreadnought retain specialized weapon P.Atk bonuses and replace the original Max CP component with permanent Max HP. Conversion need not be proportional; values deferred. This completes the identified CP-dependent skill review.

Skill Mastery: owner reaffirmed existing MOBA design: probabilistic cooldown reset or doubled eligible effect duration; hard CC may receive cooldown reset but not doubled duration; exclude R ultimates, persistent summons, resurrection and toggles. Proc rates, STR influence and remaining skill-specific eligibility deferred.

Armor set selection uses original chest icon; automatically equip matching chest, legs, gloves and boots, using same-grade generic equivalents where dedicated pieces are absent. Full-body pieces cover chest and legs.

Helmets are entirely excluded: no slot, visual asset, individual stats or set completion requirement. Apply original set bonuses without helmets.

Shield remains part of weapon configuration; original shield-specific additional armor set bonuses activate only with the corresponding shield, independently of base set bonuses.

Approved No Grade catalog: Falchion (one-handed sword), Flanged Mace (one-handed blunt), Zweihander (two-handed sword), Great Spear (polearm), Shining Knife (dagger), Composite Bow (bow), Bone Shield, Wooden light armor and Bronze heavy armor. Shield optional with compatible one-handed sword/blunt. Exact retail item names, IDs, stats, generic gloves/boots and assets require validation; no numerical tuning approved.

Approved D Grade (level 10): Elven Long Sword, Bonebreaker, Claymore, Glaive, Mithril Dagger, Light Crossbow; Brigandine heavy and Manticore Skin light only; Brigandine Shield with original conditional set bonus. Preserve original set bonuses, exclude helmets. Exact retail stats, item IDs, generic gloves/boots and assets require validation; numerical tuning deferred.

C grade at level 20 opens the five armor sets and approved weapons and shields in the [fighter catalog](../../fighter-gear.tsv).

B grade at level 30 opens eight armor sets, seven weapons and the Doom, Zubei and Avadon shields.

A grade at level 35 opens eight armor sets and seven weapons including Damascus*Damascus, plus the Dark Crystal and Nightmare shields.

S Grade level 40: owner approved Forgotten Blade, Basalt Battlehammer, Heaven's Divider, Saint Spear, Angel Slayer, Draconic Bow, Tallum Blade x Dark Legion's Edge, Imperial Crusader Shield, Imperial Crusader Heavy and Draconic Leather Light. Tallum Blade x Dark Legion's Edge is S, not A. All 27 armor sets approved. Original item identities, stats, exact components, shield bonuses and assets require verification; All weapons and shields are approved under decision 114. Numerical MOBA balance deferred.

Owner directive: equipment grade unlock does not force replacement or interrupt gameplay. Until a player chooses equipment, retain current equipment, stats, set bonuses and visuals. Confirmed armor selection replaces the entire visual and statistical set atomically. Players may configure progression templates before the match or choose equipment in real time. Preconfigured choices apply at the relevant milestone; manual choices remain pending without interrupting gameplay. No shop or base visit required. Owner waived further item catalog revalidation as a design-stage gate; implementation asset mapping and numeric balance remain separate. Previously approved global mechanics need not be reopened. Decisions 71–73 define skipped grades and editable templates.

Owner approved skipping equipment grades: when a higher grade is unlocked, players may select that grade directly without completing pending intermediate grade choices. Superseded intermediate choices are discarded without penalty. Current equipment remains active until replacement is confirmed.

Owner approved hybrid progression templates: each grade independently supports automatic preconfigured or manual weapon configuration and armor set selection. Pending manual choices do not block automatic progression of other equipment categories. Existing equipment remains active until its own replacement is confirmed or automatically applied. Skipped-grade rules apply independently per equipment category.

Owner approved editing future, unapplied template choices during a match, including switching between automatic and manual selection. Applied equipment choices remain locked until the next grade. Equipment progression conceptual design is complete.

Owner approved Heroes of the Storm-style team-wide shared XP: one XP pool and level per team, independent opposing team progression. Each eligible XP event is credited once, not multiplied by nearby allies. All team members unlock class, talent and equipment milestones simultaneously, with individual choices and existing nonblocking equipment rules preserved. XP collection eligibility, minion soak mechanics, sources, catch-up and numerical XP curve remain open; HotS-style shared XP does not automatically approve every HotS collection rule.

Decision 75 gives nearby living heroes automatic shared minion XP, with no last-hit requirement. For the Black Lion’s March playtest, decision 307 supersedes the rule that a missed award is immediately lost. A missed guard leaves a team XP globe.

Owner approved six team XP sources: lane minions (proximity), neutral monsters (team kill), enemy heroes (team kill), enemy structures (team destruction), map objectives (team capture), and passive XP over time. All credit the shared team pool once. XP values, passive rate, curve and catch-up mechanics deferred to balancing.

Owner approved global death and respawn: no XP, level, equipment, talent or class loss; respawn at base except specific resurrection mechanics; respawn time increases with team level; cooldowns continue during death; base respawn restores full HP and MP; dead players continue receiving team progression unlocks. Existing resurrection-specific rules remain intact. Respawn duration curve deferred to balance.

Owner approved universal Return to Base (Recall): available to every class from level 1 via dedicated input outside Q/W/E/D/R; channel interrupted by movement, actions or incoming damage; successful channel teleports to allied base where HP and MP recover; no consumables or MP cost. Channel duration deferred to balance. Distinct from class-specific teleport skills.

Owner approved global HP/MP recovery: natural regeneration in and out of combat, applicable passive modifiers retain their individual conditions; accelerated HP/MP recovery at base; full HP/MP on base respawn. No universal accelerated out-of-combat regeneration and no HP/MP potion consumables. Rates and combat-state timing deferred to balancing.

Owner approved six primary attributes STR, DEX, CON, INT, WIT, MEN; preserve original racial/archetype base attributes and equipment/skill modifiers. No manually allocated attribute points, dyes or tattoos. Original Interlude formulas are the baseline, adapted only where MOBA needs justify it. Exact formulas and numerical tuning deferred.

Owner approved natural derived-stat progression by level and class, distinct from fixed racial/archetype primary attributes. Preserve original Interlude growth relationships as baseline, adapting the original level progression to 40 MOBA levels during numerical balancing. Equipment, skills and talents modify effective stats separately. Exact formulas and curves deferred.

Owner selected rechargeable Soulshot and Blessed Spiritshot charges as the global shot model. Limited stock, dedicated automatic consumption toggle, eligible physical/magical amplification based on Interlude mechanics, natural out-of-combat recharge and full restoration at base; normal combat without amplification when depleted. No purchase, inventory or gold. Pool architecture, exact eligibility, consumption, recharge rates and capacity remain open.

Owner approved one shared rechargeable Shot Charges pool per character for Soulshots and Blessed Spiritshots. Eligible action determines physical or magical shot effect automatically; both draw from the same reserve. Capacity, consumption costs, recharge and toggle details remain subject to design and balance.

Owner approved action-specific variable Shot Charges consumption, rather than weapon-specific costs. Eligible basic attacks, offensive skills and healing skills have individually tunable costs; AoE consumes once per execution, not per target; actions without shot benefits consume none. Exact costs deferred to balancing.

Owner confirmed Model A for Shot Charges: no regeneration during combat, natural regeneration exclusively out of combat, full restoration at base. Capacity, recharge rate and combat exit timing deferred to balancing.

Owner approved three Shot Charges activation modes: OFF (no consumption), SKILLS ONLY (eligible skills only), ALL (eligible basic attacks and skills). One dedicated input cycles the modes outside Q/W/E/D/R. All modes use the shared pool and action-specific costs; insufficient-charge behavior and initial mode remain open.

Owner approved insufficient Shot Charges behavior: execute eligible action normally without amplification when reserve is below its cost; no partial consumption; retain selected activation mode and resume amplification automatically when sufficient charges return; empty reserve indicator greyed out. Shots conceptual design complete; numerical tuning, exact eligibility verification, initial mode and minor UI details deferred.

Owner directs buff/debuff mechanics to follow original retail Interlude, not generic MOBA stacking. Preserve original effect groups, incompatibilities, priorities, replacement/reapplication, dispel and resistance rules; verify per-effect data and original slot/overflow behavior before implementation. Private-server customizations and later chronicles are not authoritative. Explicit MOBA adaptations require separate justification and approval; existing approved adaptations remain intact. Exact effect catalog, durations and numerical tuning pending.

Owner approved recalibrating buff durations for 30–45 minute MOBA matches while preserving original Interlude relative duration relationships and effect identities. Exact durations deferred to numerical balancing; original compatibility and replacement rules remain unchanged.

Owner approved no artificial simultaneous buff slot cap. Compatible buffs coexist without slot overflow or eviction; original Interlude incompatibility, replacement and dispel rules remain. Divine Inspiration is unnecessary as a slot expansion mechanic. This explicitly supersedes original slot-cap/overflow preservation in decision 88.

Owner approved no global crowd-control diminishing returns. Preserve Interlude resistance categories, effect-specific success probabilities and existing approved control mechanics. Evaluate sustained stun-lock risk through duration, cooldown and success probability balancing; exact formulas and values deferred.

Owner approved no friendly fire: offensive basic attacks, skills, AoE and hostile debuffs cannot affect allies; beneficial healing, buffs and resurrection respect allied affiliation and skill eligibility. Summons inherit owner affiliation. No PK, Karma, PvP Flag or forced allied attacks. Neutral monsters have separate eligibility rules. Existing approved HP costs and allied damage transfer mechanics remain intact.

Owner approved target-based combat as global baseline, preserving original Interlude skill targeting, positional requirements and AoE geometry, subject to existing approved MOBA adaptations. Do not arbitrarily convert targeted skills into skillshots. Existing Target Lockout and forced targeting rules remain. Exact ranges, geometry and eligibility require original-source verification and balancing.

Owner confirmed movement and input controls follow the existing implemented Heroes of the Storm model. Do not redesign or specify movement/automatic approach here; existing implementation is authoritative for controls. Decision 93 remains valid for skill targeting semantics. Implementation behavior was reported by owner, not independently audited.

Owner approved removal of temporary buffs and debuffs on death, retaining equipment, talents, passives and ongoing cooldown timers. Explicit death-persistent effects such as Soul of Phoenix are exceptions. Resurrection does not restore removed buffs. Existing approved skill-specific death behavior remains intact.

Owner approved level-up resource handling: preserve current HP and MP percentages when their maxima increase through natural level progression; no additional restoration of HP, MP or Shot Charges; no cooldown reset. Dead characters receive shared progression without resurrection. Existing skill-specific resource rules remain intact.

Owner approved uninterrupted class evolution during combat at levels 10/20/30. Retained skills preserve cooldowns; direct upgrades inherit remaining cooldown time; genuinely new skills are immediately available. Passives and masteries update automatically; HP/MP percentages and existing buffs/debuffs persist. Existing explicit skill-specific transition rules remain intact.

Owner approved talent selection at levels 5/15/25/35: immediate application, permanent choice for the match, manual selection may be deferred without blocking progression or class evolution, pending talents remain available at later milestones, no cooldown reset, preserve HP/MP percentages when maxima change. Talents are cumulative unlike replaceable equipment.

Owner approved HotS-style Fog of War: shared allied vision, unseen areas concealed, terrain occlusion, and bush concealment as an environmental MOBA mechanic. Do not invent class invisibility or detection skills for the Interlude kits. Mirage, Trick and Bluff remain target disruption/Target Lockout, not invisibility. Exact visibility parameters and implementation details deferred.

Owner approved HotS-style collision and body blocking: allied and enemy heroes and minions have physical collision; positioning enables tactical blocking. Movement skills and summons follow their specific rules, including existing anti-exploit summon constraints. Collider dimensions and pathfinding details deferred to implementation.

Owner approved no universal mounts or mount-based travel acceleration. Preserve class movement speed advantages both in and out of combat, including rotations and objective access. Movement skills, talents and buffs retain their strategic value. Map scale and travel distances should account for natural class movement speeds. Numerical map and speed tuning deferred.

Owner approved excluding Healing Fountains. Preserve natural class sustain, recovery passives, talents, equipment, support skills and strategic return to base. No universal lane-side healing fountains. Existing base recovery and shot recharge rules remain intact.

Owner approved excluding Regeneration Globes. Minions do not drop universal HP/MP recovery globes. Preserve class-specific sustain, support skills and strategic return to base, consistent with decisions 101–102.

Owner approved HotS-style Mercenary Camps using Lineage II monsters: neutral camps grant shared team XP on eligible kills, capture after defeating camp monsters, captured monsters push the corresponding lane, periodic camp respawn and distinct camp categories. Monster selection, locations, stats, capture and respawn timing deferred to map design and balancing.

Owner approved Raid Bosses as high-difficulty strategic map objectives using Lineage II identity and HotS objective structure. Boss-specific abilities, resistances, shared team XP and map-specific strategic rewards, including lane pressure or temporary team benefits. Encourage cooperative tank/healer/DPS play; preserve existing approved boss immunities including Lethal restrictions. Boss selection, encounter design, rewards and numerical values deferred to map design and balancing.

Owner approved HotS-style defensive structures and victory condition with Lineage II castle/fortification visual identity: Towers, Gates, Walls, Forts, Keeps and Core. Destroying enemy Core wins the match; eligible structure destruction grants shared team XP. Layout, lane count, structure-specific mechanics and numerical values deferred to map design and balancing.

Owner approved 5v5 matches with unrestricted team composition: no mandatory roles, race or class quotas, or duplicate-class restrictions. Individual class progression may diverge during the match. Team synergies and weaknesses emerge naturally from chosen kits.

Owner approved aCis primary-stat curves as MOBA mathematical baseline, not a claim of exact retail equivalence. Human Fighter STR/DEX/CON/INT/WIT/MEN = 40/30/43/21/11/25. B(x)=floor(100*a^(x-b)+0.5)/100; (a,b) respectively (1.036,34.845), (1.009,19.360), (1.030,27.632), (1.020,31.375), (1.050,20), (1.010,-0.060). Historical Prima 2004 comparison was reported in discussion; source provenance and exact constants should be independently rechecked before implementation. Reference: https://github.com/VytautasBoznis/l2.skilas.lt/blob/master/aCis_gameserver/java/net/sf/l2j/gameserver/skills/Formulas.java . Next: class HP/MP growth, distinguish original data from MOBA level mapping.


## HP/MP growth — decision 116
Owner approved C2 mapping MOBA 1/10/20/30/40 to Interlude 1/20/40/68/80, piecewise linear effective level. Normalize intermediate growth segments to meet the next class base anchor continuously, preserving source endpoints and no artificial promotion bonus. For a segment of length N, source base B, increment A and next base C, use M=2*(C-B-A*N)/(N*(N+1)); evaluate B+A*n+M*n*(n+1)/2. Keep final segment source coefficient. Third-job kit unlock at MOBA 30 does not move the original growth boundary at effective level 76. Apply racial CON/MEN multipliers separately; preserve resource percentages. No CP. See [HP-MP-GROWTH.md](../balance/hp-mp-growth.md). This is a MOBA adaptation, not verified retail data. Dark Fighter numeric validation and Unity integration remain pending.


Dark Fighter numeric baseline for decision 116 is now calculated and validated across all four on-time routes; see [HP-MP-GROWTH.md](../balance/hp-mp-growth.md) and [dark-fighter-hp-mp.csv](../../Reference/fighter/dark-fighter-hp-mp.csv). Delayed transfers, independent coefficient corroboration and Unity integration remain pending.


117. Owner approved delayed class transfer resource behavior: team level and natural HP/MP growth continue while the current class remains active. On transfer recalculate maxima for the selected class at current effective level and preserve current HP/MP percentages, without bonus healing, shot refill or cooldown reset. Implementation proposal (not separately owner-approved): extend the current normalized segment beyond its next growth anchor using its terminal derivative, rather than extrapolating quadratic acceleration; verify against all legal delayed-transfer routes before adoption. Shared ancestry segments have identical next base anchors in the current Fighter dataset. Decision 116 on-time tables remain unchanged. HP/MP growth design baseline complete for both Fighter races; independent coefficient corroboration and Unity implementation/tests remain outstanding. Regeneration and skill/equipment modifiers are separate balance work.


118. Owner approved movement-independent natural HP/MP regeneration. Remove sitting, standing and running regeneration multipliers; combat movement does not alter natural regeneration. Preserve CON/MEN influence and level scaling. Relax remains a passive regeneration modifier without sitting. Source C6 Formulas.java calcHpRegen/calcMpRegen and getRegeneratePeriod: original movement factors 1.5 sitting, 1.1 stationary, 1 walking, .7 running; original tick 3 seconds. MOBA tick cadence, base rates, level modifier and base-zone acceleration remain to be validated/decided. Source: https://github.com/Hl4p3x/L2JServer_C6_Interlude/blob/f3d3b329657c0f031dab107e6d4ceb5ddad0bea6/java/org/l2jserver/gameserver/model/skills/Formulas.java


119. Owner approved continuous HP/MP regeneration: convert the original three-second tick amount into a per-second rate by dividing by three; integrate rate over simulation elapsed time, clamp to resource maxima, and retain fractional precision. No movement modifiers (decision 118). Base rates, level modifier and base-zone acceleration still require validation.


## Regeneration numeric baseline (decisions 118–119)
Pinned C6 source f3d3b329657c0f031dab107e6d4ceb5ddad0bea6: datatables/xml/PlayerTemplateData.java sets baseHpReg=1.5 and baseMpReg=.9; model/actor/instance/PlayerInstance.java getLevelMod=(89+level)/100; model/skills/Formulas.java calcHpRegen/calcMpRegen. With C2 effective level L (fractional evaluation), HP/s=max(1,(1.5+(L>10?(L-1)/10:.5))*((89+L)/100)*CONbonus)/3; MP/s=max(1,(.9+.03*(L-1))*((89+L)/100)*MENbonus)/3. Human CON/MEN bonuses 1.58/1.28; Dark 1.14/1.30. Unit server rates assumed, no movement modifiers, no skills/equipment/zone modifiers. Preserve original HP formula threshold. See [fighter-regeneration.csv](../../Reference/fighter/fighter-regeneration.csv). This is a source-derived baseline, not final gameplay tuning. Base-zone acceleration and passive modifiers remain pending; independent retail corroboration and Unity tests not performed.


120. Owner approved full HP/MP recovery in base within ten seconds. Implementation interpretation: continuous recovery of 10% of each maximum resource per second simultaneously, replacing natural regeneration while inside the designated recovery zone, clamped to maxima. No racial or class penalty. Full resources on respawn remain unchanged. Base recovery is a MOBA adaptation, not an Interlude source value. Natural regeneration baseline remains as in fighter-regeneration.csv; passive modifiers and Unity integration/testing remain pending.


121. Owner approved preserving Esprit's original running condition as a skill-specific exception to movement-independent natural regeneration. Applies in and out of combat; stopping removes only Esprit's additive bonus. C6 skill 171 ranks HP/tick 2.5,3,3.5,4,4.5,5,5.5,6; MP/tick .8,.9,1,1.1,1.2,1.3,1.4,1.5. Divide by three for continuous rates. Other verified C6 additive modifiers: Relax 226 +5 HP/tick (adapted out-of-combat passive, no sitting); Fast HP Recovery 212 HP/tick 1.1,1.6,1.7,2.1,2.6,2.7,3.4,4; Focus Mind 191 MP/tick 1.1,1.5,1.9,2.3,2.7,3.1. Source pinned f3d3b329657c0f031dab107e6d4ceb5ddad0bea6, dist/game/data/stats/skills/0100-0199.xml and 0200-0299.xml. Rank acquisition and MOBA talent rank mapping remain pending; no Unity tests performed.


Regeneration passive rank evidence: [fighter-regeneration-passives.csv](../../Reference/fighter/fighter-regeneration-passives.csv), source pinned C6 dist/db_installer/sql/install/skill_trees.sql. Proposed mapping: first integer MOBA level whose effective C2 level reaches original acquisition, gated by actual selected talent (Fast HP Recovery/Focus Mind 15, Esprit 25); Relax starts at 1 per approved kit. Highest eligible rank replaces earlier rank, not cumulative; ranks may be skipped at talent selection. Mapping is proposed, not yet explicitly owner-approved. Source coefficients verified; no Unity tests or independent retail corroboration.


122. Owner approved regeneration passive rank progression in fighter-regeneration-passives.csv, including Focus Mind rank 1 at MOBA 15 instead of C2 level 18. Subsequent ranks follow C2 thresholds; highest eligible rank replaces previous ranks, gated by actual talent selection. Relax begins at 1, Fast HP Recovery at 15, Esprit rank 5 at 25. Stage 3/13 regeneration conceptual baseline complete. Independent retail corroboration, gameplay tuning and Unity implementation/tests remain pending.


123. Owner approved original C6 player derived-stat multipliers using fractional C2 effective level L: F=(89+L)/100; P.Atk STRbonus*F, M.Atk INTbonus^2*F^2, P.Def F, M.Def MENbonus*F. Preserve original operation ordering; equipment replacement offsets and mastery ordering still require validation. Sources: Hl4p3x/L2JServer_C6_Interlude f3d3b329657c0f031dab107e6d4ceb5ddad0bea6 Formulas.java and oonym/l2InterludeServer 4a89de6427a4148308aaedc24f87c5db93b35f40 Formulas.java. Both L2J lineage, not independent retail proof. No Unity tests performed.


Derived-stat source validation (stage 4.2): all 27 Fighter templates (Human IDs 0–9, 88–93; Dark Elf IDs 31–37, 106–109) share raw base P.Atk 4, M.Atk 6, P.Def 80, M.Def 41. Source: Hl4p3x/L2JServer_C6_Interlude f3d3b329657c0f031dab107e6d4ceb5ddad0bea6 dist/game/data/stats/playerTemplates.xml. These are raw template inputs, not equipped combat stats. Preserve source baseline under existing authenticity directive; equipment offsets, weapon replacement/addition and mastery ordering pending. No independent retail corroboration or Unity tests.


Stage 4.3 source evidence: C6 item XML 0000-0099 uses set order 0x08 for pAtk/mAtk (weapon replaces template attack), enchant 0x0C. Weapon Mastery 141 uses mul 1.085 at 0x30 and add 2/3/4 at 0x40; STR*level at 0x30. Dual Weapon Mastery 144 uses weapon-conditioned add at 0x40, 37 ranks 23.7–129.3. Source pinned f3d3b329657c0f031dab107e6d4ceb5ddad0bea6. No new owner decision required for source replacement rule. Full gear and mastery rank audit remains pending; no Unity tests.


124. Owner clarified equipment is not an inventory or individually manipulable items. Armor sets are indivisible progression selections with consolidated full-set stats, including original helmet contribution where applicable, without a separate helmet slot or visual requirement. Preserve original aggregate set bonuses. Shield remains a separate equipment contribution and conditional set-bonus input; do not conflate shield defense with ordinary P.Def. Source slot offsets are reference-only and should be folded into aggregate set values rather than runtime inventory logic. Jewelry representation remains unresolved. Numerical set audit and Unity implementation/tests pending.


125. Owner approved incorporating the aggregate M.Def of a grade-matched jewelry set into each Armor Set automatically. No independent jewelry selection, inventory or runtime jewelry slots. Same-grade armor sets share the jewelry M.Def baseline, with original set-specific modifiers applied separately. All five original jewelry slots are represented by the aggregate, replacing the raw 41 M.Def baseline; apply MEN bonus and C2 level factor according to decision 123. Exact jewelry families, source IDs and aggregate values per grade remain to be verified; previous illustrative family list is not approved source data. Unity implementation/tests pending.


126. Owner approved automatic mastery rank progression using C2 effective level mapping. Preserve source skill IDs, class acquisition and inheritance, weapon/armor conditions and highest eligible rank per ID (never stack previous ranks of the same ID). Respect actual acquired class and approved talent gates; no skill points or manual training. Source XML confirms generic Weapon Mastery 141 multiplier 1.085 at 0x30 and flat ranks 2/3/4 at 0x40; specialized weapon masteries and armor mastery flat bonuses and Magic Resistance 147 at 0x40. Preserve distinct same-name skill IDs and original operation priorities. Full 27-template skill-tree acquisition audit, cross-ID inheritance verification, equipment aggregates and 40-level numerical validation remain pending; Unity implementation/tests not performed.


4.6 acquisition audit: fighter-mastery-acquisition.csv contains 1182 source SQL rows matching Mastery or Magic Resistance for the 27 Human/Dark Fighter class IDs, including shield, cubic and third-job skill masteries. C2 threshold is first integer MOBA level whose effective L2 level meets source min_level; actual class and approved kit/talent gates still apply. Source pinned Hl4p3x/L2JServer_C6_Interlude f3d3b329657c0f031dab107e6d4ceb5ddad0bea6 dist/db_installer/sql/install/skill_trees.sql. This is raw acquisition evidence, not a final inherited mastery or stat table. Equipment aggregate and inheritance/effect audit remain pending.


127. Owner clarified every Armor Set must represent all five original armor slots (chest, legs, head, gloves, feet), regardless of original set-bonus membership. Fill missing slots with equivalent-grade and equivalent equipment-tier original pieces, preserving source set bonus requirements separately. Full-body armor covers chest and legs once. Aggregate P.Def includes all five slots, including helmet without a runtime slot or visual requirement; fighter residual innate P.Def is 4 before level scaling. Shield remains separate. Exact complementary item IDs and values require source audit; no invented set bonuses. Apply to all grades and both fighter rosters.


128. Owner approved Bronze Set (NG Heavy, chest ID 26) granting +5% P.Def as an original Interlude of the Storm adaptation, not a retail Interlude set bonus. Apply a separate 1.05 P.Def multiplier while the Bronze Set is equipped, independent of shield selection. Preserve complete armor slot aggregate under decision 127. Exact operation priority relative to other modifiers and Unity implementation/tests remain pending.


### Equipment numerical extraction
All 27 armor P.Def totals are in fighter-armor-complete-source.tsv (NG/D/C filler selections are design choices under decision 127). Jewelry baseline in fighter-jewelry-baseline.csv uses two earrings, two rings and one necklace, conventional top-grade unenchanted pieces from pinned C6 item XML 0800-0899, 0900-0999 and 0100-0199. Totals NG 98, D 168, C 224, B 252, A 295, S 333. C uses Nassen's Earring and Binding ring/necklace; equivalent Blessed pieces exist. No epic jewelry or independent slots. Next audit set skill operations and inherited mastery totals; Unity implementation and tests pending.


### Owner clarification — complete armor set invariant
Reinforces decisions 124 and 127: every armor set is granted complete and indivisible, with all five original armor slot contributions (full-body armor counted once) and every ordinary set bonus automatically active. Individual chest, legs, head, gloves and boots requirements are source provenance only, never runtime activation conditions. The only equipment-dependent variation within an armor set is the shield, according to class eligibility and actual equipped shield; preserve original matching-shield conditional bonuses. This does not waive intrinsic weapon-specific effect predicates (e.g. Majestic archery) or grant enchant bonuses automatically. Composite adaptation remains pending.


### Owner decision — breath capacity
Remove breath capacity bonuses entirely, without replacement or compensation. Applies to Doom Heavy (3525) and Doom Light (3527), preserving all other effects. Retain original XML as provenance. Weight capacity and Composite replacement remain separate pending decisions.


### Decision 129 — approved weight and breath adaptation
Remove all weightPenalty and breath effects without compensation, except Composite (3512), whose sole ordinary bonus is replaced with +5% Max HP (multiplier 1.05). Preserve Composite matching shield skill 3546 (M.Def multiplier 1.0526). Preserve all other original effects. Affected weight skills: 3512,3521,3531,3539,3555; breath skills 3525,3527. Bronze decision 128 remains +5% P.Def. Raw source XML remains unchanged. Composite multiplier operation priority to be verified during numerical integration; Unity implementation/tests pending.


### 4.6.9 inherited equipment mastery rank baseline
fighter-inherited-mastery-ranks.csv contains 1918 highest eligible rank rows across 10 routes x 40 MOBA levels, using on-time class promotions at 10/20/30 and C2 source thresholds. Includes IDs 141,142,144,147,153,208,209,216,217,227,231,232,233,257. Retains inherited IDs without further rank progression where descendants lack acquisition. This is an acquisition baseline only, not a runtime grant list: actual class, approved kit/talent restrictions, equipment predicates, delayed promotion and cross-ID stacking must still be checked. Next extract numerical operations per rank and validate against source calculator. Unity tests pending.


### 4.6.10 mastery effect extraction
Preserved 14 source skill definitions in fighter-mastery-effects-source.xml and expanded rank tables into 733 explicit operations in fighter-mastery-effects.json (skill_id, rank, operation, stat, order, value, condition_xml). Shield Mastery 153 multiplies rShld by 1.5/1.7/1.85/2 with Shield condition. Raw extraction is not final runtime behavior; verify source calculator stacking, kit restrictions and polearm target count adaptation. Next extract weapon and shield item numerical baselines. Unity tests pending.


### 4.6.11 weapon and shield baseline
All 50 selected equipment IDs (40 weapons, 10 shields) found in pinned C6 item XML. Raw definitions in fighter-weapon-shield-source.xml and tabulated metadata in fighter-weapon-shield-baseline.tsv. No enchant or SA applied. Shyeed's Bow has 227 attack speed vs 293 Draconic; A grade weapon families have mixed original tiers. Damascus*Damascus has no explicit accuracy operation (blank, not missing item). All selected shields have base rShld 20 and evasion -8. Preserve raw shot counts as provenance, not a new gameplay decision. Next validate calculator operation stacking and consolidate runtime effects; Unity tests pending.


### 4.7 source calculator priority verification
Pinned C6 Calculator.java addFunc inserts in ascending order, equal priorities in insertion order (documentation does not guarantee a semantic tie order); calc executes sequentially. Formulas.java FuncPAtkMod is 0x30 (STR*level), not 0x20; MAtk/PDef/MDef are 0x20. Equipment set 0x08, enchant 0x0C, armor additions 0x10, common multipliers 0x30, flat mastery additions 0x40. Baseline PAtk=W*STRbonus*F*product(mul0x30)+sum(flat0x40); PDef=(4+armor)*F*product(mul0x30)+sum(flat0x40); MDef=jewelry*MENbonus*F*product(mul0x30)+sum(flat0x40). These expressions apply only to extracted baseline operations, not arbitrary buffs. Distinct-ID stacking still requires acquisition/runtime audit; equal-priority mixed operations need explicit deterministic policy if encountered. Source: Hl4p3x/L2JServer_C6_Interlude f3d3b329657c0f031dab107e6d4ceb5ddad0bea6 java/org/l2jserver/gameserver/model/skills/{Calculator,Formulas}.java. Unity tests pending.


### 4.7.1-2 mastery stacking and normalized armor effects
Creature.java addSkill keys by skill ID, removes old skill-owned functions on replacement, and adds new functions; distinct IDs coexist subject to predicates. fighter-inherited-mastery-operations.tsv joins all 1918 rank records to 3050 operations, zero missing references. fighter-armor-set-effects.json contains 98 operations across all 27 sets, matching shield IDs preserved, Majestic bow predicate preserved, seven weight/breath effects removed per decision129, Bronze and Composite custom multipliers included. Custom priority 0x30 inferred from comparable source multipliers; not separately owner-approved. Source XML unchanged. Next numerical integration, primary-stat recalculation, kit and delayed promotion validation. Unity tests pending.


### 4.7.3 illustrative S-grade reference scenarios
fighter-s-grade-reference-scenarios.csv contains ten level-40 on-time promotion scenarios, effective L2 80, F=1.69. Representative loadouts chosen for comparison, not new equipment eligibility decisions: Duelist Draconic dual, Dreadnought Imperial pole, Knights Imperial sword+matching shield, rogues Draconic dagger/bow, Spectral Dancer Imperial dual. Apply set STR/MEN changes before racial bonus, source mastery and set multipliers before flat mastery additions. Excludes talents, active effects, other kit passives, HP/MP, attack cadence and final shield chance. Rounded display only. These are preliminary numerical scenarios, not a validated runtime calculator or full 40-level matrix. Next verify loadout eligibility and primary-stat inputs, generate reproducible calculator and tests. Unity tests pending.


### 4.7.7 CoreWerk regression evidence
Pinned revision cceb1bf5b45a396136beac409d1b0bcf6b238b8f: ten exact Git blobs reconstructed and SHA-1 verified on core-01 in /tmp/fighter-cceb1bf-k09f2yas. python3 -m unittest -v test_fighter_reference_calculator: six tests passed, including 400 route-level pairs with fixed NG equipment, 12.960 seconds, exit 0, MCP command 2bbf84d8798f4e49bc187b475a5e2556. Private HTTPS clone lacked credentials; authorized connector and bounded MCP file transfer used instead. Tests do not establish legal loadout coverage or combat formula accuracy. Next grade-progressing reference matrix and regeneration passives; Unity pending.


### 4.7.8 Grade-progressing reference matrix
Generator generate_fighter_reference_matrix.py committed f32ea6f5c68e98c3a42f0cb234901b63e89e40bf; CoreWerk execution exit 0, command 58b4bfa841a4427d9e73c4a3cc34f63f, 400 unique route-level rows, positive finite HP/MP/PAtk/PDef/MDef. CSV /tmp/fighter-cceb1bf-k09f2yas/fighter-reference-matrix.csv SHA256 b93ef64a76ea20636a5a8738f860d53abac75f821c292468ddceec902ecf9c9d. Reproduce with python3 generate_fighter_reference_matrix.py > fighter-reference-matrix.csv. Illustrative equipment choices only, not legal loadout policy; no talents, active effects or class-specific regen passives. Next integrate selected regeneration passives and validate equipment eligibility, then attack cadence and combat formulas. Unity pending.


### 4.7.9 Conditional regeneration reference
fighter_regeneration.py commit 8c504130f1852050e04dafc50d1286de0b769314 implements decisions 118-122: Human Relax out of combat, selected Warrior Fast HP Recovery, Knight Focus Mind, TH Esprit while running, highest eligible rank, base replaces natural rates with max/10. CoreWerk command 85f8758b30b0416f898db232e27daa49 exit 0, 13 assertions passed (inline tests, not yet committed as regression suite). Input rank CSV Git blob verified. Separate reference function, not runtime integration; assumes on-time class progression, selected talents supplied by caller. Next persist tests and audit attack speed/cadence source before damage formulas. Unity pending.


## 4.8 Combat attribute source audit
Pinned C6 Formulas.java: https://github.com/Hl4p3x/L2JServer_C6_Interlude/blob/f3d3b329657c0f031dab107e6d4ceb5ddad0bea6/java/org/l2jserver/gameserver/model/skills/Formulas.java . FuncPAtkSpeed priority 0x20 multiplies weapon speed by DEX bonus; FuncMAtkSpeed multiplies by WIT. calcPAtkSpd returns integer 470000/rate ms (2700 if rate<2); bow reuse and actual attack scheduling still require audit. FuncAtkCritical priority 0x09 multiplies weapon critical by DEX bonus and 10 for players. FuncAtkAccuracy and FuncAtkEvasion priority 0x10 add 6*sqrt(DEX)+L+max(0,L-69)+max(0,L-77), original integer level; fractional effective L is proposed reference adaptation, not new approval. calcHitMiss clamps per-mille (80+2*(accuracy-evasion))*10 after positional condition multiplier to 200..980; exact integer RNG boundary and stat truncation pending. calcShldUse multiplies modified shield rate by DEX bonus, then 1.3 against bows; facing checks unless Aegis 316 or Aegis Stance 318. Exact shield geometry, critical caps, bow cadence, stat getter truncation and independent source comparison pending. No new MOBA rule approved. Prior temporary C6 clone absent; immutable GitHub source fetched instead. Next audit Creature/CreatureStat/PlayerStat and weapon reuse, compare older L2J source, then implement tested reference functions.


### 4.8.5 Attack scheduling and stat caps
Pinned C6 Creature.java calculateReuseTime: integer weapon reuse multiplied by reuse modifier (compound assignment truncates), bow reuse=int(reuse*345/PAtkSpd). doAttackHitByBow schedules hit at timeAtk and next ready at timeAtk+reuse; dual receives timeAtk/2, schedules independent half-damage hits at timeAtk/4 and timeAtk/2 (integer divisions). CreatureStat.java truncates accuracy/evasion after expertise penalty, PAtkSpd after armor expertise penalty and configured cap; critical getter int(int(raw*10+0.5)/10) capped. Config.java defaults MaxPAtkSpeed 1500, MaxPCritRate 500; configurable, not approved MOBA caps. Older pinned oonym Formulas.java corroborates 470000/rate, sqrt(DEX)*6, DEX scaling and bow shield multiplier 1.3; same L2J lineage, not retail proof. Next extract selected bow reuse values, hit positional conditions, exact RNG boundaries and implement tested reference. Source paths java/org/l2jserver/gameserver/model/actor/Creature.java, actor/stat/CreatureStat.java and java/org/l2jserver/Config.java at previously pinned C6 revision. No new gameplay decisions.


### 4.8.6 Bow source parameters
fighter-bow-cadence-source.csv: all six selected bows lack atk_reuse override; pinned C6 Weapon.java constructor defaults bow atk_reuse to 1500, other types 0. MP consumption NG/D/C/B/A/S 3/6/8/9/10/11 from item XML 0200-0299, 7500-7599, 8600-8699. Nominal cycle 987500/PAtkSpd ms at reuse modifier 1, actual sum of separately truncated terms. MP costs are source evidence, not newly approved gameplay. calcCrit uses rate > Rnd.get(1000); hit positional multiplier definition and RNG implementation remain to be located. Next implement and test cadence reference, then positional conditions and damage. No new gameplay decisions.


### 4.8.7 Cadence executable reference
fighter_cadence.py and test_fighter_cadence.py committed 0e4b89cc2d65ad7c32e1091d4035429cda7edbc3 and 732967608f1d34a6cf6798d661dcfec280a03627. CoreWerk command 8a81cb713d2e46cc84a095b9588520af exit 0, seven unittest cases passed. Sword DEX30 speed416 cycle1129ms; bow speed322 attack1459 reuse1607 cycle3066ms; dual hit offsets329/658ms. Reference assumes supplied speed modifiers and no expertise penalty; source cap configurable, not MOBA approval. Standalone module not yet integrated with equipment calculator or Unity. Next audit hitConditionBonus and RNG, implement accuracy/evasion/crit/shield reference, then damage. No new gameplay decision.


### 4.8.8 Combat probability reference
Pinned C6 hitConditionBonus.java and dist/game/data/stats/hitConditionBonus.xml: front 0, side +5, back +10, height >50 +3, <-50 -3, night -10; additive modifier percentages, rain -3 XML ignored by parser. Rnd.java get(bound) returns 0..bound-1; hit threshold inclusive gives nominal 80% -> 80.1%, clamp endpoints 20.1/98.1%; critical and shield strict comparison yield ceil(rate)/bound (subject to bounds). fighter_combat_probability.py ad4f476b61c372f7bb4bdb0d7e963b353fe6428b, tests 5abf46cdd0aede6719e4b0bf4c0d045df968bddf. CoreWerk d8b4d41ad7cf460b9a1e00127761c519 exit 0, nine tests passed. Standalone reference; effective fractional level and aggregate modifiers supplied by caller, facing eligibility external, no new positional/night/height policy approved. Next audit physical damage and critical modifiers, then integrate reference modules. Unity pending.


## 4.9 Physical damage source audit
Pinned C6 and older oonym Formulas.java calcPhysDam agree on 70*damage/defence, soulshot doubles PAtk before adding skill power (positive skill SSBoost applies to power only when charged), shield adds ShldDef to denominator by default, weapon vulnerability after division, uniform positive random factor [1,1.1). C6 critical numerator=(damage+calcStat(CRITICAL_DAMAGE,damage))*critVuln+criticalFlat; older source uses getCriticalDmg, further audit required. C6 Config defaults AltShieldBlocks=false, AltPerfectShieldBlockRate=10 (strict comparison 100-rate < Rnd.get(100) gives 9% conditional on block), fighter physical multiplier 1, dagger skill armor divisors heavy 2.5/light 2/robe 1.8 (configurable emulator-specific, not approved MOBA rules). Perfect block sets intermediate damage to 1 before PvP/fighter/class multipliers. C6 adds noble 1.04, summon PvP .9, optional class damage settings; do not assume adoption. Basic attack random variance differs from item rnd_dam; dagger blow and magic paths separate. Next audit critical defaults, actual config files, blow handler and skill SSBoost, then implement tests. No new gameplay decision.


### 4.9.5 Physical damage executable subset and blow audit
fighter_physical_damage.py 2144a707870972c24fa7502437f276bc1e334358; tests 79e46568c701d73d723e2b5f7233b4a50cae0256; CoreWerk bfc3b8463a664c798ee17903a529a427 exit 0, seven tests passed. Explicit resolved modifiers, standard shield mode only, no NPC/noble/summon/class settings; neutral critical stat multiplier 1 assumed pending getter audit. C6 calcBlowDamage differs: crit vulnerability and flat additions apply to charged PAtk before skill power, Vicious Stance special functions, independent skill critical doubles numerator, 70/defence then critical stat modifier, dagger vulnerability and weapon random multiplier. Source explicitly describes armor divisors as late C4 quick fix intended for removal; do not adopt silently. Next verify actual critical stat defaults, blow random and skill handler, extract skill power and SSBoost. No new gameplay decision; Unity integration pending.


### 4.9.8 Dagger blow reference
C6 calcBlow uses integer (DEX-20)/100, so ordinary DEX does not change that term; separate skill critical uses baseCritRate*10*DEX bonus. Creature.getRandomDamageMultiplier uses inclusive integer [-rnd_dam,+rnd_dam] percent. CreatureStat.getCriticalDmg delegates calcStat with supplied initial damage, supporting neutral multiplier 1. fighter_blow_damage.py 6f6913a08ccffa914b9156fc52b8ad075a6c0dea; corrected tests 936260bcf19e5ad7c452426351a877a32ddae74b. Initial test failed due binary floating point 110.00000000000001 -> strict threshold 111/1000; corrected expectation, CoreWerk b0f86e31f0c94b66a50e28e8796bbffe exit0 eight tests passed. Vicious flat is resolved input, handler positional gates and actual skill rank data pending; no automatic adoption of integer DEX quirk or armor divisors. Next extract skill power/SSBoost and blow handler. Unity pending.


## 4.10 Physical skill rank source catalog
fighter-physical-skill-source.csv commit ea9f909d0310320d8fc703ac8078a8e75cb6658a. Extracted 1010 unenchanted rank rows across 47 PDAM/BLOW/CHARGEDAM definitions from pinned C6 skill XML ranges 0000-0499. Columns id,name,rank,type,power,mpConsume,magicLvl,SSBoost,baseCritRate,reuseDelay,hitTime,coolTime,castRange,condition,num_charges,lethal1,lethal2. Blank means absent/unresolved, not zero. Includes unrelated class skills as source superset; not approved kit or acquisition list. magicLvl is not acquisition level. Next validate table lengths and defaults, join actual skill_trees acquisition and approved kits, audit blow handler and cooldown scaling. Extraction not yet independently regression tested. No new gameplay decision.


### 4.10.2 Physical skill acquisition join
fighter-physical-skill-acquisition.csv commit c06f23e01401bfd8625bd5405d18b3a1671f791e. Joined pinned C6 skill_trees.sql for 27 Human/Dark Fighter class IDs against physical source catalog by skill ID and rank. 1064 acquisition rows, 34 distinct skills, zero unmatched ranks within catalog IDs and zero duplicate class/skill/rank keys. C2 minimum is first integer MOBA level whose effective L2 level reaches original min_level. This is source acquisition evidence only; starting skills, early third job kit grants, replacements and talents require approved kit overlay. Catalog excludes other skill types and XML outside 0000-0499. Next audit approved kit mapping and resolve rank initialization exceptions; no new gameplay decisions. No CoreWerk execution this slice; join checks executed in connector orchestration.


### 4.10.3 Active kit rank reference
fighter-physical-kit-rank-reference.csv commit ff6150b7bf40fbb65733e9eda8e9baff9d6a062f. Joined canonical HumanFighter/classes.json and DarkFighter/classes.json active skills against source acquisition ancestry for ten on-time routes, levels 1..40. 863 rows, 698 source-eligible, 165 early_grant_unresolved across 21 class/skill pairs. No invented early ranks. Only physical catalog IDs and direct skills entries; conditional slot metadata, talents, delayed transfers and nonphysical skills not modeled. Next review early grant rank policy (first rank floor versus other compression) with owner, then preserve slot conditions and validate coverage. Connector-side extraction only; CoreWerk regression pending. No new gameplay decisions.


### Decision 130 — skill rank by class stage
Owner approved top original rank within the current class stage for skills complete in that stage, analogous to top-grade equipment. Initial Fighter Power Strike (3), Mortal Blow (16), Power Shot (56) use rank 9 from MOBA level 1, power 70/210/187 respectively. Mortal Blow and Power Shot may continue rank evolution in descendant classes with additional original ranks. Preserve meaningful continuous rank progression for skills classified as evolving within a stage; replacement skills use the corresponding new stage, exclusive third-job skills use their original class values at grant. Do not indiscriminately max every skill or use global max across descendants. Classify remaining skills against source and approved kits before applying; mastery decision 126 unchanged. Rank matrix regeneration and tests pending.


### 4.10.4 Stage rank reference under decision 130
fighter-physical-kit-stage-ranks.csv 73388d8cbe227bf01dc1cb16872e86c207834b43; fighter-physical-rank-policy.csv e0cfea9744c5bdaf2965c8098eb3ee204aae47a8. 863 rows, 55 class/skill policies, zero missing rank/power. Implementation interpretation: max acquired-stage original ranks for first and initial jobs, continuous C2 for second-job rank series with minimum own rank floor at early grant, single third-job ranks granted immediately, inherited second-job series continue after transfer. This stage-based classification is provisional beyond explicit starter approval; inspect exceptions individually, especially inherited Sting and late Sonic variants. Source eligible matrix retained unchanged. Connector checks only; reproducible generator and CoreWerk regression, nonphysical skills, slot conditions, delayed transfers pending. No new owner decision.


### 4.11.1 Skill timing source reference
Pinned C6 Creature.java 1616-1672 and Formulas.java calcMAtkSpd: ordinary hit and recovery times independently truncate base*333/PAtkSpd (magic MAtkSpd). Reuse truncates base*resolved reuse rate, then truncates *333.0/speed. Static hit/reuse, force buff, effect-while-casting and potion exceptions preserved; magic spiritshots truncate hit/recovery *0.70, not reuse. Source mastery reset is a resolved input, not blanket MOBA eligibility. CreatureStat getters use template base MReuseRate for both channels. fighter_skill_timing.py 31b9fae3ad7ee88692434efb62dd79beb2fffacc; tests d31e3c6f991bcfa4cca04cd99b97943d6c9bb157; CoreWerk 5c0cd1ba22a642f282d1ada965e7b922 exit0 8 tests. Next audit static flags, actual scheduling and reuse start, extract per-skill timing metadata and integrate rank/equipment scenarios. No new gameplay decisions; source timings not final MOBA tuning.


### 4.11.2 Timing flags and cooldown start
Pinned C6 model/Skill.java defaults staticReuse/staticHitTime false, hitTime/coolTime/reuseDelay 0, SSBoost 0, baseCritRate 0 for PDAM/BLOW and -1 otherwise. Creature.java disables skill for reuseDelay >10 before scheduling cast launch, so cooldown overlaps execution. Ordinary hitTime >210 schedules phase 1 at hitTime-200; force/effect-while-casting phase 2 at hitTime; <=210 immediate launch path. Do not infer actual damage timestamp from phase 1; subsequent handler audit pending. fighter-physical-skill-timing-source.csv fd89f95da3848199471f5987ae8396ced7768e2b contains 47 definitions, none explicit static flags true; Soul Breaker has rank table hit/cool fields retained as references (outside current Fighter kits). Scope only physical catalog, not all buffs/ultimates. Next combine stage ranks, cadence and timing into representative equipment scenarios; audit actual damage scheduling. No new gameplay decision or Unity change.


### 4.11.3 Weapon-specific timing scenarios
fighter-physical-timing-scenarios.csv a7eb2fe7dd2c4f1697f1cc436615e1cefcb6e69c. 1083 rows expanded from 863 stage-rank rows using canonical class/skill weapon gates, unlocked grade, base weapon speed and racial DEX bonus (Human 30, Dark 34). Zero missing weapons or nonfinite numeric results. Unbuffed weapon-only speed; armor set primary stat changes and attack speed passives/talents not yet applied, no claim of full effective speed. Grade upgrades assumed selected immediately. Isolated repeat interval max(execution,reuse), not rotation simulation; shared slots/charges and MP sustain not modeled. Connector checks only. Next integrate full equipment/passive speed and damage/MP budget, audit missing skill types. No new gameplay decision.


### 4.11.4 Armor and automatic attack speed scenarios
fighter-physical-armor-timing-scenarios.csv b788b5da5712fc7d147fbd597051b97e1382cee1: 3995 rows, finite results, expanded legal armor families at unlocked grade. Apply unconditional armor DEX and pAtkSpd effects, racial DEX bonus, automatic Boost Attack Speed 168 (C6 XML ranks 1.05/1.07/1.10; acquisition Rogue36, TH46/58), cap1500 source reference. TH grant starts rank1 at level20, rank2/3 by C2; Adventurer inherits. Talent rank and temporary buffs excluded; source cap not separately approved. No full rotation or Unity integration. Connector-side generation only; reproducible generator and regression pending. Next magic timing/damage and healing catalog, plus remaining passive effects.


### 4.12.1 Magic/heal source catalog
fighter-magic-heal-source.csv ea7baa18667719ac687a20c971b5130befa000e3: 137 unenchanted rows across IDs69,70,262,279,289,341,342; no unresolved rank table fields. Includes related curse/control for classification, not all magical skills. Drain Health absorbPart .2, Life Leech .8; Holy Blessing HEAL, Sacrifice HEAL with HP cost, Touch of Life HEAL_PERCENT power50 HP1215 reuse1200000 plus HoT, Touch of Death DEBUFF power90 not damage, Lightning Strike PARALYZE power82..108 not automatically MDAM. C6 Formulas.calcMagicDam 91*sqrt(MAtk*shotMultiplier)/MDef*power*vulnerability; shot multiplier1/2/4, configurable failure/crit and PvP modifiers, deathlink factor2*(1-currentHP/maxHP). Next audit actual heal/drain/paralyze handlers, acquisition rank mapping and magic failure/crit; no new MOBA decision. Source values not final tuning; connector extraction only.


## Owner directive — baseline finality
All previously delineated formulas, numerical values, rank policies, equipment, regeneration, damage, cadence and timing definitions are binding initial MOBA balance, including those previously labeled provisional/reference/pending solely because testing, implementation or playtesting was outstanding. This directive supersedes those status labels throughout historical records. Only genuinely missing information or unresolved design conflicts remain design pending. Tests, reproducibility, coverage gaps and Unity integration are separate engineering work; do not reopen established values merely for validation. Continue Fighter magic/healing and remaining effects using original C6 values where compatible with approved adaptations. Do not advance Mystics.


### 4.12.2 Binding healing and drain formulas
C6 Heal.java: ordinary HEAL = power * shotHeal (1/1.3/1.5 for none/SPS/BSS) * target heal effectiveness; independent of MAtk. HEAL_PERCENT = target maxHP * power/100, bypasses shot and heal effectiveness in source. HEAL_STATIC = power. All clamp to missing HP. SkillDrain.java with approved CP removal: truncate magical damage to integer, absorb base + absorbPart * min(damage,target current HP), clamp to caster missing HP; Drain Health .2, Life Leech .8. No overkill absorption. EffectHealOverTime.java adds tick amount and clamps maxHP; Touch of Life source 50 HP each second for 120 ticks, immediate 50% maxHP, HP cost1215, gainHp1.3/cancelVuln.7/debuffVuln.7; retain already approved MOBA duration/cooldown adaptations over source if present. Sacrifice uses rank HP cost and ordinary heal formula. These formulas are defined, not provisional. Source-specific NPC/siege/GM exceptions excluded from MOBA. Remaining genuine information gaps: magic crit/failure probability and exact HP cost eligibility; rank acquisition join not yet generated (engineering). No new design choice beyond owner directive.


### 4.12.3 Binding magic critical and casting baseline
C6 CreatureTemplate default baseMCritRate5, playerTemplates baseMAtkSpd333; Formulas WIT multiplier, CreatureStat integer truncation and Config defaults cap MAtkSpd1999, MCrit300 per thousand, McritMulDif1, MagicCriticalPower3. Armed Fighter base casting floor(333*WITbonus), magic crit floor(5*WITbonus)/1000 capped .30. Human WIT11 bonus .64 speed213 crit.003; Dark WIT12 .68 speed226 crit.003. MagicFailures defaults false: ordinary magic damage has no independent random failure roll in baseline; MDef and vulnerability still apply, debuff success separate. Optional source failure formula documented: success Rnd(10000)>round(100*1.3^(targetLevel-skillMagicLevel)), second roll half damage if success and target-attacker<=9 else1; disabled. fighter_magic_balance.py ce48b1ca269ff844920f3d419a8a7b8224e7b56a; tests 2b9f741d7f5a955c4881d0c60f93075fb9fae0ae; CoreWerk a30fbe75d3f14afdbf3d9492759cbe5e six tests pass. Adopt constructor config defaults under owner baseline directive, not independent retail proof. Next HP cost eligibility and rank acquisition; then debuff success formulas. No Mystic progression.


### 4.12.4 Binding magic kit rank and HP cost definitions
fighter-magic-kit-ranks.csv f5b9ae24b92b466488701de3247ecd19b6a87c9d: 151 direct canonical slot/route/level rows, all joined to source. Decision130 stage maxima for initial/first and exclusive third skills, C2 progression for second-job series even when introduced later in MOBA (Lightning Strike at30 rank3 then rank5 at40). Dark starter Drain2 power22, first Knight Drain16 power46, Life Leech1 at20,12 at30,15 at40. Holy Blessing3/31/37 at20/30/40; Sacrifice1 at20 replaced by Touch of Life at30. MP initial and main costs separate, sum for total. C6 PlayerInstance rejects cast if currentHP <= nominal HP cost; Creature execution consumes modified HP cost capped at currentHP-1, so skill cost itself cannot kill caster even if damaged during cast. Preserve both checks; no CP. Touch of Death cost1004, Touch of Life1215. No automatic grant of source-only skills. Blank source costs treated as zero. Next debuff success and control formulas. Definitions binding; generator and runtime integration separate engineering.


### 4.13.1 Binding typed debuff probability
C6 Formulas.calcSkillSuccess/calcEffectSuccess: truncate integer power divided by SaveVs racial bonus (1 if absent), then for magic truncate times 14*sqrt(MAtk*shot)/MDef. Resolved vulnerability v: if v=0 skip multiplier (source quirk, not immunity); if v<0 use 1/(1-.075*v), otherwise use 1.3*v unless >1 then v; clamp multiplier .5.. .9 and truncate rate multiplication. If lvlDepend nonzero add signed ceil(abs(delta)/5)*5, delta skill magicLvl if positive else attacker level minus target level; use effective C2 levels for MOBA comparison. Clamp to skill min/max defaults1/99 then multiply configured chance modifier default1 and truncate. Strict Rnd(100)<rate. Explicit immunity or applicable invulnerability blocks before chance floor. Untyped effect uses raw effectPower roll; CANCEL typed effect bypasses this roll, removal handler separate. No additional Tenacity stat introduced. fighter_effect_probability.py 126c4d36e380e1fe3543b62f27e168e571cb6636; tests 9610ca2e688a524dc71adb137abe194b4351d581; CoreWerk 6552f91fbe5d44e8974181c91d8ae49b eight tests pass. Effective fractional level mapping is an adaptation consistent with C2; source defaults adopted, not retail proof. Next extract per-kit effect metadata and durations, respect existing MOBA adaptations.


### 4.13.2 Binding active effect source values
fighter-active-effects-source.json 381e51c0e899e747c54b6df7ad424594ae808eff captures 44 canonical active skill definitions with effects, rank tables, stat operations and predicates from pinned C6 XML. Base effects separated from enchant blocks; self-closing parsing corrected. Adopt original numeric stat modifiers unless existing MOBA adaptation overrides; original durations are provenance, existing adapted durations take precedence. Shield Stun power80 CON; Stun Attack/Stunning Shot/Thunder Storm secondary power50; Lightning Strike secondary power40 MEN, skill power82..108; Freezing Strike runSpd .7, Hex pDef .77, Power Break pAtk .8/.77, Hamstring Shot runSpd .5, Shock Blast pDef/mDef .7, Dance Fury pAtkSpd1.15, Concentration mAtkSpd1.3 cancel-40, Siren mCritRate3. Preserve CP removal and canonical kit restrictions; source effects do not override custom Guard Stance, charge rules or target handling. Next resolve rank-specific operations and canonical duration overrides, then passive catalog. Source extraction is not runtime handler dispatch; Lightning Strike dual chance path requires handler inspection before combining rolls.


### 4.13.3 Binding passive/talent numeric catalog
fighter-passive-talent-source.json e138dd093df5bc5ecfa65841662edafd38921f2e covers all 57 distinct canonical passive/talent IDs. fighter-passive-talent-operations.json 05f53d69ae27961d7aa2996402b6f7c8bcbbde29 resolves 966 unenchanted operations across 56 IDs, zero unresolved numeric values; Cubic Mastery143 has handler semantics rather than stat operations. Explicitly strip enchantNfor blocks. Numeric source values binding subject to canonical adaptations: Master of Combat430 +80 PAtk and convert maxCp1.05 to maxHp1.05 with original weapon predicate; Knighthood429 heavy +86.9 PDef and shield defense1.1; Archery431 bow +200 PAtk/+100 range; Assassination432 dagger +70 PAtk and mutually exclusive positional blowRate1.03 (not triple stacking); Inner Rhythm428 dance MP .9; Wisdom328 root/sleep/mental vulnerability .8; Health329 bleed/poison .8. Thrill Fight attack speed1.05/1.1 and movement .8; Lionheart stun/root/sleep/paralyze .6/.4/.2, cancel .9. Catalog includes active/toggle talents; do not grant all as permanent passives. Source CP operations excluded except approved conversion, existing talent triggers and duration adaptations prevail. Next resolve canonical talent ranks/triggers and skill mastery handler, then remaining active effect rank operations. Engineering extraction not runtime integration.


### 4.13.4 Skill Mastery and inherited talent triggers
C6 Formulas.calcSkillMastery uses resolved skillMastery stat (talent330 adds2) times STR bonus for Fighters, strict integer Rnd(100)<value, hence ceil(value)/100. Human STR40 and Dark STR41 both 3%. fighter_skill_mastery.py implements this and canonical exclusions (R, toggles, persistent summons, resurrection); eligible self-buffs double duration, other eligible skills reset shared slot; hard CC never doubles duration. Self-buff precedence chosen to resolve the existing either/or rule. Existing HUMAN-FIGHTER.md triggers binding: Warlord/Dreadnought Thrill Fight on Battle Roar, Lionheart on Provoke; Gladiator Lionheart on War Cry, Duelist on entering Riposte with independent lockout; Dark Avenger/Hell Knight Lionheart on Hate/Vengeance once per cast; Sonic Move on successful Focus/Rage charge generation, no stacking. Use original rank modifiers already cataloged; do not restore source active MP costs to triggered talents. Numeric trigger durations/lockout and selected talent rank assignment still require canonical resolution; Sanctuary custom magnitude has no direct source. No Mystic advancement.


131. Owner approved Sanctuary evolution: Paladin level-25 selected talent reduces physical damage dealt by affected enemies to allies by 23% (original C6 skill97 pAtk multiplier .77 adapted to outgoing physical damage). On promotion to Phoenix Knight at level30, the inherited selected talent automatically extends the same 23% reduction to magical damage. No additional talent selection, no reduction against applying tank. Hate/Vengeance triggers and independent post-taunt window remain as approved. Post-taunt duration not yet approved; do not assume proposed 3 seconds is binding.


Decision 132: Sanctuary defined, 15 seconds total from application, independent of taunt duration. Decision 131 scope and 23% magnitude unchanged. Next: triggered talent duration/reuse policy, starting with Thrill Fight; preserve original numbers unless actual MOBA incompatibility.


### Decision 149 — Natural passive inheritance and build specialization (owner approved)
All source-verified natural combat passives are automatic, inherited by class ancestry, highest eligible source rank per ID using C2 and actual promotion; preserve equipment predicates and existing mastery replacement rules. Selected talents specialize via separate incremental bonuses, never gate natural ranks. No extra input or slots. HumanFighter/classes.json restores known catalog passive IDs from all 2490 Human acquisition rows in pinned C6 skill_trees.sql (f3d3b329657c0f031dab107e6d4ceb5ddad0bea6); listed IDs are eligibility, not unconditional rank-one grants. Existing talent selections retained pending incremental magnitude audit; Accuracy/Vicious Stance free conversions remain suspended. Vital Force 148 is a sitting-only passive requiring adaptation review; Acrobat 173, Boost Breath 195, Quiver of Holding 418, Lucky 194, Expertise 239, Create Common Item 1320, Divine Inspiration 1405 are noncombat/system passives requiring applicability classification, not invented combat bonuses. Full XML classification of remaining uncatalogued IDs, generated tables, Unity integration and tests pending. Existing active kits unchanged. Audit additions:
- Human Fighter: none
- Warrior: Weapon Mastery, Armor Mastery, Boost HP, Fast HP Recovery
- Human Knight: Weapon Mastery, Armor Mastery, Magic Resistance, Focus Mind, Sword Blunt Mastery
- Rogue: Long Shot, Critical Chance, Weapon Mastery, Armor Mastery, Boost Attack Speed, Quick Step, Esprit, Critical Power, Boost Evasion, Acrobatic Move
- Gladiator: Weapon Mastery, Armor Mastery, Boost HP, Fast HP Recovery, Polearm Mastery, Sword Blunt Mastery
- Warlord: Weapon Mastery, Armor Mastery, Boost HP, Fast HP Recovery, Sword Blunt Mastery
- Paladin: Weapon Mastery, Armor Mastery, Magic Resistance, Focus Mind, Sword Blunt Mastery
- Dark Avenger: Weapon Mastery, Armor Mastery, Magic Resistance, Focus Mind, Sword Blunt Mastery
- Treasure Hunter: Long Shot, Weapon Mastery, Armor Mastery, Esprit, Bow Mastery, Acrobatic Move
- Hawkeye: Weapon Mastery, Armor Mastery, Boost Attack Speed, Esprit, Critical Power, Dagger Mastery, Acrobatic Move
- Duelist: Weapon Mastery, Armor Mastery, Boost HP, Fast HP Recovery, Polearm Mastery, Sword Blunt Mastery, Wisdom, Health, Skill Mastery
- Dreadnought: Weapon Mastery, Armor Mastery, Boost HP, Fast HP Recovery, Sword Blunt Mastery, Wisdom, Health, Skill Mastery
- Phoenix Knight: Weapon Mastery, Armor Mastery, Magic Resistance, Focus Mind, Sword Blunt Mastery, Wisdom, Health
- Hell Knight: Weapon Mastery, Armor Mastery, Magic Resistance, Focus Mind, Sword Blunt Mastery, Wisdom, Health
- Sagittarius: Weapon Mastery, Armor Mastery, Boost Attack Speed, Esprit, Critical Power, Dagger Mastery, Acrobatic Move, Wisdom, Skill Mastery
- Adventurer: Long Shot, Weapon Mastery, Armor Mastery, Esprit, Bow Mastery, Acrobatic Move, Wisdom, Skill Mastery


### Decision 149 audit continuation
Classified all 177 distinct IDs in 2490 Human C6 acquisition rows against source XML: 42 passive, 120 active, 15 toggle, zero unknown. See HumanFighter/passive-talent-audit.json for all 48 talent classifications. Natural passive talent choices are incremental specialization, not gates; early/cross-class starter choices remain distinct. Do not invent extra source ranks for single-rank passives; incremental magnitude still requires design. Remaining eight passive IDs classified by applicability in audit; Vital Force, fall damage, death penalty and buff cap need explicit mechanics check. Holy Armor 197 source darkVuln .93/.9, mpConsume 7/9, ManaDamOverTime time5 val0; current general M.Def adaptation is not source-equivalent, handler costs pending. Relax 226 source mpConsume2, Relax effect time2 val2; upkeep handler pending. Accuracy and Vicious Stance free-passive conversions remain suspended. No extra slots or interface clicks. No active kit or talent replacement made in this slice; generator and Unity validation pending.


### Decision 150 — impactful passive specialization (owner approved)
Each selected passive specialization adds 100% of the natural passive contribution, not 100% of the entire character stat. Supersedes adjacent-rank delta and half-strength single-rank proposals. Additive operations double their contribution with one matching talent; multiplicative operations double deviation from unity (1.1 -> 1.2, .8 -> .6, 2 -> 3). Multiple matching selections contribute independently; natural ranks remain highest eligible source rank, with original predicates. Early starter talents use first source rank before natural acquisition as existing proposal, then track natural rank where available; exact cross-class rank mapping remains pending. Wisdom/Health 20% -> 40% resistance; Skill Mastery stat +2 -> +4. Discrete mechanics (including polearm target count), probability caps and other incompatibilities require separate evaluation. No new slots, no free MP-consuming toggle conversions. Unity and generated tables not yet validated.


### Decision 151 — Polearm Mastery specialization (owner approved)
Selected Polearm Mastery talent doubles both natural additive P.Atk and atkCountMax contributions under decision 150, preserving polearm equipment predicate. Source rank 1 +4.5 P.Atk/+5 targets becomes +9/+10; rank 45 +129.3/+10 becomes +258.6/+20. These are additive contributions, not final target capacity. Preserve original geometry and no artificial secondary-target damage penalty. Runtime target selection and tests pending.


### Decision 152 — shared auxiliary skill controls
Owner directs auxiliary 1/2/3/4 controls for generic cross-class skills, not every toggle or every MP-consuming skill. Class-defining mechanics remain Q/W/E/D/R (including Riposte Stance, Focus Attack, Thrill Fight). Stable global bindings: Accuracy 1, Vicious Stance 2, only available when selected and eligible; empty slots remain empty, no compaction. Manual independent toggles preserve original MP upkeep (Accuracy coefficient .2 every 5s, Vicious Stance .4 every 5s), auto-off on insufficient MP; no hold or additional click required. Duelist Tap D Sonic Focus (8), Hold D Sonic Rage (345), shared charge pool; Gladiator D remains Sonic Focus. Supersedes previous inverse mapping and free passive conversions. Exact runtime cost handler, auxiliary schema/generator and Unity tests pending. Slots 3/4 unassigned.


### Decision 153 — Holy Armor elemental identity (owner approved)
Restore Holy Armor (197) original Dark vulnerability multipliers .93/.90 (7%/10% resistance), replacing general M.Def adaptation. Preserve Paladin/Phoenix Knight talent eligibility. Source OP_TOGGLE, mpConsume 7/9, ManaDamOverTime time5 val0; actual periodic handler semantics and control mapping remain pending, no free passive conversion authorized. Class-specific skill is not automatically assigned to generic auxiliary bar. Runtime and tests pending.


### Decision 154 — Passive stationary recovery (owner approved)
All eligible skills whose original purpose is stationary/resting HP or MP recovery, including Relax (226) and Vital Force (148), become permanent passive resource regeneration modifiers, active in and out of combat, with no MP upkeep, sitting, immobility, manual activation or action slot. Preserve original resource identity and class eligibility; do not grant Relax to Dark Fighter. This supersedes the out-of-combat restriction in decision 121 and the recovery-toggle review in decision 149. Existing Relax baseline +5 HP per original three-second tick remains the initial rate (+5/3 HP/s); Vital Force magnitude and acquisition require source verification. Existing base recovery replacement and Esprit running condition remain unchanged. Combat toggles and active combat heals/drains are excluded. Machine-readable records, reference calculator, generated tables and Unity integration/tests must be synchronized; documentation approval is not runtime validation.


### Decision 154 — Owner revision (supersedes previous decision 154)
Remove globally skills designed exclusively for stationary/resting resource recovery, including Relax (226) and Vital Force (148). They grant no passive or active effects, consume no slots and are not converted to combat regeneration. Applies to all races and classes, including Human and Orc Fighter Relax and all Vital Force lineages. Rationale: Recall and base recovery replace MMORPG downtime; permanent combat regeneration would introduce an unintended racial/class advantage. Preserve natural regeneration, Fast HP Recovery, Focus Mind and Esprit (original running condition), and combat heals/drains. Supersedes all earlier Relax grants, rates and passive inheritance references and the previous decision 154; historical source values remain evidence only. No nerf coefficients approved. Structured records, generated matrices, reference calculator and Unity must be synchronized and tested before implementation is considered complete.


### Decision 155 — Non-applicable system passives (owner approved)
Globally exclude Acrobat (173), Boost Breath (195), Quiver of Holding (418), Lucky (194), Expertise (239), Create Common Item (1320), and Divine Inspiration (1405), because their original fall damage, underwater breathing, inventory, early penalties, grade penalties, crafting and buff-cap systems are not applicable to the MOBA. No substitute combat bonuses, talent grants or slots. Preserve source records as historical evidence. This supersedes the applicability review in decision 149 for these IDs. Does not exclude Acrobatic Move or other genuine combat passives. Synchronize structured records, generated matrices and Unity; implementation and tests remain pending.


### Decision 156 — Holy Armor auxiliary control (owner approved)
Paladin and Phoenix Knight use auxiliary key 1 for Holy Armor (197) when its talent is selected. Neither class has Accuracy or Vicious Stance available. Preserve stable Accuracy 1 and Vicious Stance 2 wherever eligible; class-specific toggles may occupy the first otherwise unassigned auxiliary slot without displacing generic skills or dynamically compacting bindings. Holy Armor remains a manual independent MP-consuming toggle with Dark resistance per decision 153. Exact original periodic cost handler remains to be verified. Structured records, generated tables and Unity integration/tests pending.


### Decision 157 — Holy Armor recurring MP (owner approved)
Holy Armor remains a manual toggle on auxiliary key 1, with Dark resistance 7%/10%, recurring MP consumption and automatic deactivation on insufficient MP. Preserve original C6 cost and cadence once verified; no speculative upkeep coefficient or interval approved. C6 L2J XML lists mpConsume 7/9 and periodic ManaDamOverTime time=5 val=0; this is insufficient to establish retail upkeep. Exact activation charge behavior also remains to be verified. Numeric source investigation and structured/runtime synchronization pending; do not treat zero upkeep as approved.


### Decision 158 — Talent specialization revision (owner approved)
Supersede decision 150's universal +100% contribution rule: meaningful specialization is the goal, not a universal multiplier. Evaluate each talent individually against original C6 values, combat formulas and actual build impact. Passive talents must belong to the character's natural class progression tree; no cross-tree passive grants. Review all Human Fighter talents individually in progression order, then Dark Fighter; preserve approved individual values unless they conflict with these principles or magnitude review identifies a problem. Earlier acquisition within an eligible lineage requires explicit review; no invented rank policy. Do not advance Mystics. Structured records, generated tables and Unity synchronization pending.


### Decision 159 — Tattoo slots (owner approved)
Tattoos are an independent attribute customization system using original Interlude dyes, names and icons, not class skill talents. Unlock one slot at MOBA level 5, two at first class level 10, three at second class level 20; maximum three thereafter. Level 5 is the initial Tattoo choice; class talents remain separate at later milestones. Dye potency progresses over the match; exact tiers, replacement rules, original trade-offs and aggregate caps require source catalog review before approval. Do not invent dye values. Structured/runtime synchronization pending.


### Decision 160 — Tattoo potency progression (owner approved)
Use only original balanced dye variants with equal positive and negative attribute modifiers. Maximum unlocked potency: level 5 +1/-1 (Dye), level 10 +2/-2, level 20 +3/-3, level 30 +4/-4 (Greater Dye). Exclude economically inferior unequal-penalty variants. Slot counts remain decision 159. Exact class restrictions, aggregate attribute caps, item IDs/icons and replacement interaction remain to be verified. Structured records and Unity integration pending.


### Decision 161 — Tattoo aggregate limits (owner approved)
Preserve original aggregate limits: net Tattoo bonus at most +5 per attribute; negative modifiers have no separate cap, but final attribute cannot fall below 1. Equipment bonuses are independent of the Tattoo +5 cap. All previously unlocked dye potencies remain available. Class eligibility and exact cap enforcement behavior require source verification. Structured records and Unity integration pending.


### Decision 162 — Original class eligibility (owner approved)
Preserve the original C6 per-class dye eligibility matrix. At MOBA level 5 use the intersection of immediate first-class descendants' ordinary Dye permissions. Human Fighter and Dark Fighter each have eight combinations: six physical STR/DEX/CON directions and INT/WIT in both directions; no MEN combinations. Source: https://github.com/Hl4p3x/L2JServer_C6_Interlude/blob/f3d3b329657c0f031dab107e6d4ceb5ddad0bea6/dist/game/data/Hennas.xml (180 entries, 60 balanced). Original ordinary/Greater grade class gates conflict with early MOBA potency progression; preserve attribute-pair eligibility by class, with grade remapping subject to next decision. Icons and Unity integration pending.


### Decision 163 — Greater Dye transition (owner approved)
Use ordinary Dye at level 5 and Greater Dye from level 10 onward, retaining all unlocked balanced potencies and original attribute-pair eligibility. Owner additionally requires a dedicated, easy-to-understand Tattoo selection widget communicating benefits and drawbacks clearly during play. Detailed interaction design remains proposed, not approved. Structured data and Unity implementation pending.


### Decision 164 — Tattoo selector UX (owner approved)
Dedicated Tattoo widget, independent of talents: select gain attribute, eligible sacrifice attribute and unlocked potency; show original dye name/icon, slot occupancy, green benefits and red drawbacks, and live before/after derived-stat preview using actual combat formulas. Validate class eligibility and cumulative limits. Selection may be deferred. Apply updates local selection/preview rather than sending a chat message; support replacement, upgrade and removal. Exact timing of permitted edits remains pending. Approved conceptual prototype, not Unity implementation; original icons and structured synchronization pending.


### Decision 165 — Tattoo modification windows (owner approved)
At levels 5, 10, 20 and 30, unlock one configuration opportunity for the entire Tattoo loadout. Players may fill, upgrade, replace or remove eligible Tattoos, or defer the choice. Once confirmed, lock the loadout until the next milestone. No free changes at base or outside combat. Unused opportunities do not imply additional confirmations; exact deferred-window behavior remains to be specified. Structured/runtime synchronization pending.


### Decision 166 — Tattoo build templates (owner approved)
Integrate Tattoo loadouts into existing pre-match build templates, with independent configurations at levels 5, 10, 20 and 30. Validate each stage against class eligibility, unlocked slots/potency and cumulative caps. Manual selection remains available. Templates do not grant extra modification windows. Structured records and Unity implementation pending.


### Decision 167 — Tattoo resource preservation (owner approved)
Verified consistency with decisions 100, 101, 102, 116 and 117: preserve current HP and MP ratios when Tattoo loadout changes alter maxima, in either direction. Reuse existing progression resource handling for equipment/class/talent changes; no extra heal, shot refill, cooldown reset or resurrection. Explicit skill-specific resource behavior remains intact. No blanket change to temporary combat effects. Structured/runtime synchronization pending.


### Decision 168 — Deferred Tattoo selection (owner approved)
At levels 5/10/20/30 make the Tattoo selector available without opening automatically. Player may defer confirmation without blocking combat or progression. Unconfirmed opportunities do not accumulate: the latest milestone supersedes earlier windows, with current slot and potency limits. Confirm once, then lock until next milestone. Tattoo functional design approved; original icon mapping, structured synchronization and Unity implementation/tests remain engineering work. Resume individual Human Fighter talent review at level 15 under decision 158.


### Decision 169 — Warrior Boost HP talent (owner approved)
Level 15 Boost HP (211) adds 100% of the natural flat HP contribution, retaining actual ancestry and C2 rank progression. Warrior ranks 1/2/3 at effective levels 20/28/36 grant 60/100/150 HP; Gladiator/Duelist retain rank 3; Warlord/Dreadnought advance ranks 4–10 at 43/49/55/62/66/70/74 with 200/250/300/350/400/440/480 HP. At MOBA 40 talent adds 150 vs 480 HP respectively (2.78% vs 7.87% of baseline including natural passive, excluding gear/Tattoos/other effects). Unequal synergy is intentional to preserve class identity; no universal multiplier policy reinstated. Source pinned C6 skill 211 XML and skill_trees.sql. Structured/runtime sync pending.


### Decision 170 — Warrior Fast HP Recovery talent (owner approved)
Level 15 talent adds 100% of natural Fast HP Recovery (212) flat regeneration contribution, continuous in/out of combat, respecting original ancestry and C2 rank acquisition. Warrior ranks 1/2 at effective 24/32; both Gladiator and Warlord branches ranks 3–8 at 40/46/52/58/68/74. Use verified XML rank table, not illustrative calculations; rank 8 +4 HP per tick, talent adds 4/3 HP/s (80 HP/min). Base recovery override unchanged. Structured/runtime sync pending.


### Decision 171 — Warrior Accuracy talent (owner approved)
Preserve original Accuracy (256) toggle +3 accCombat, auxiliary key 1, activation MP 1, recurring MpConsumePerLevel coefficient 0.2 every 5 seconds, automatic deactivation on insufficient MP. Talent unlocks toggle, no doubled effect. Decision 152 remains binding. Warrior level 15 talent review complete. Next Human Knight Shield Mastery. Structured/runtime sync pending.


### Decision 172 — Shield Mastery talent (owner approved)
Level 15 Knight talent adds 100% of natural Shield Mastery (153) contribution to shield block rate, replacing rank multipliers 1.5/1.7/1.85/2 with 2/2.4/2.7/3 when selected. Preserve shield predicate, DEX, matching set modifiers, bow multiplier, directional eligibility and probability bounds. Does not double shield defense or guarantee damage immunity. Apply same individual specialization rule to repeated eligible Shield Mastery selection, with independent additive deviations from natural multiplier; repeated selection interaction remains to be reviewed at its milestone. Structured/runtime sync pending.


### Decision 173 — Focus Mind (owner approved)
Knight level 15 talent adds 100% of natural Focus Mind (191) flat MP regeneration contribution, with rank 1 talent bonus immediately at selection even before natural acquisition at MOBA 18. Natural acquisition remains unchanged; thereafter talent tracks highest eligible natural rank. Original per-3-second rank values 1.1/1.5/1.9/2.3/2.7/3.1; effective L2 acquisition 36/43/49/55/64/72, identical Paladin and Dark Avenger branches. Continuous combat/out-of-combat regen; base recovery override unchanged. Structured/runtime sync pending.


### Decision 174 — Deflect Arrow (owner approved)
Knight level 15 talent converts original active Deflect Arrow (112) into permanent talent-gated passive, no MP cost or slot. Preserve original bowWpnVuln multipliers .84/.76/.68/.60, original ancestry and effective L2 rank acquisition 24/32/43/49 (Knight ranks 1/2, Paladin and Dark Avenger ranks 3/4; inherited by third jobs). At selection rank 1 already eligible. No doubled contribution. Knight level 15 talent review complete. Structured/runtime sync pending.


### Decision 175 — Boost Evasion (owner approved)
Rogue level 15 talent adds 100% of natural Boost Evasion (198) flat rEvas contribution. Original ranks +2/+3/+4 become +4/+6/+8 total when selected. Rogue acquires rank 1 at effective L2 24; Treasure Hunter ranks 2/3 at 46/58, inherited by Adventurer; Hawkeye/Sagittarius retain rank 1. Preserve original hit formula and bounds. Structured/runtime sync pending.


### Decision 176 — Critical Chance (owner approved)
Rogue level 15 talent adds 100% of natural Critical Chance (137) base critical rate contribution. Original basemul rCrit .2/.3/.4 becomes .4/.6/.8 total with talent. Rogue rank 1 effective L2 28, Treasure Hunter ranks 2/3 at 40/49 inherited by Adventurer; Hawkeye/Sagittarius retain rank 1. Preserve base-relative operation and separate blow success formula. Structured/runtime sync pending.


### Decision 177 — Quick Step (owner approved)
Rogue level 15 talent adds 100% of natural Quick Step (169) flat runSpd contribution: original +7/+11 becomes +14/+22 total. Rogue rank 1 effective L2 28; both Treasure Hunter and Hawkeye rank 2 at 43, inherited by third jobs. Preserve flat operation, not whole-speed multiplier. Human Fighter level 15 talent review complete. Structured/runtime sync pending.


### Decision 178 — Sonic Move (owner approved)
Gladiator level 25 selected Sonic Move (451) triggers on successful Sonic Focus/Rage charge generation, shared 60-second internal reuse from activation, 15-second duration, no additional MP or charge consumption, no stacking or refresh during lockout. Rank 1 +40 runSpd immediately at talent selection; rank 2 +66 at effective L2 68 (MOBA 30, subject to actual eligible ancestry). Original acquisition 62/68, pinned C6 XML confirms reuseDelay 60000. Structured/runtime sync pending.


### Decision 179 — Vicious Stance (owner approved)
Level 25 Gladiator, Treasure Hunter and Hawkeye talent unlocks original Vicious Stance (312) toggle on auxiliary key 2, inherited by descendants. Preserve cAtkAdd ranks 35/48/64/84/109/139/166/196/229/266/306/349/379/410/443/475/509/542/576/609 and initial MP 4/5/5/6/7/7/8/9/9/10/10/11/11/12/12/13/13/13/14/14. Original effective L2 ranks 20/24/28/32/36/40/43/46/49/52/55/58/60/62/64/66/68/70/72/74. Recurring MpConsumePerLevel coefficient .4 every 5 seconds; auto-off insufficient MP. Basic physical critical attacks only, no doubled contribution. Exact upkeep handler and structured/runtime sync pending. Supersedes earlier free passive wording.


### Decision 180 — Lionheart (owner approved)
Preserve original skill 287 vulnerability multipliers .6/.4/.2 for stun/root/sleep/paralyze and .9 cancel at every rank; duration 60s, shared internal reuse 900s, no additional MP or slot. Gladiator/Warlord rank 2 at level 25 selection, rank 3 at MOBA 28 (effective 62); original ranks effective 36/49/62. Preserve approved triggers Gladiator War Cry, Duelist Riposte Stance entry, Warlord/Dreadnought Provoke, Dark Avenger/Hell Knight Hate or Vengeance; once per cast, no stacking/refresh during lockout. Dark Avenger adapted rank mapping remains separate. Structured/runtime sync pending.


### Decision 181 — Thrill Fight (owner revision)
Selected Warlord/Dreadnought Thrill Fight (130) is an independent manual auxiliary toggle, no longer on Focus Attack hold. Use auxiliary key 1 when free, preserving stable generic Accuracy key 1 and Vicious Stance key 2 bindings; never displace them. Activation costs original 21/25 MP by rank, deactivation free, no recurring MP. Preserve indefinite duration, 3s state-change lockout, +5%/+10% pAtkSpd and -20% runSpd. Rank 1 at talent selection MOBA 25, rank 2 at MOBA 26 (effective L2 55). Focus Attack remains tap toggle; both can coexist. Supersedes hold input in decisions 135/136 and class-defining input exception in 152 for Thrill Fight. Structured/runtime sync pending.


### Decision 182 — Warlord auxiliary controls (owner approved)
Warlord/Dreadnought Focus Attack natural toggle uses auxiliary key 1; selected Thrill Fight uses auxiliary key 2. Both independent, no hold input. Preserve all approved effects and costs; supersedes decision 181 key assignment and prior main-bar Focus Attack binding. Class-specific allocation explicitly approved; do not grant Accuracy or Vicious Stance through this allocation. Freed main-bar slot remains unassigned pending explicit design. Structured/runtime sync pending.


### Decision 183 — Warlord level 25 review complete
Owner reaffirmed decision 151 Polearm Mastery unchanged. Lionheart follows decision 180 with Provoke trigger; Thrill Fight follows 181/182. No new tuning. Structured/runtime sync pending.


### Decision 184 — Majesty auxiliary interaction (owner approved; numeric adaptation pending)
Selected Paladin/Phoenix Knight Majesty (82) becomes manual auxiliary toggle on key 2, Holy Armor remains key 1. Pinned C6 XML verifies original P.Def multipliers 1.07/1.11/1.15, Evasion subtraction 2/4/6 (not P.Atk), activation MP 10/18/27, active buff duration 300s and reuse 10s. Knight rank 1 effective 20, Paladin/Dark Avenger ranks 2/3 effective 40/58. Restore original evasion tradeoff, activation cost and toggle lockout proposed for owner confirmation, not yet approved. Structured/runtime sync pending.


### Decision 185 — Majesty numeric adaptation (owner approved)
Selected Paladin/Phoenix Knight Majesty auxiliary key 2: P.Def multipliers 1.07/1.11/1.15, P.Atk multipliers .93/.89/.85, no Evasion penalty (deliberate MOBA departure from C6). Activation MP 10/18/27, free deactivation, no upkeep, indefinite while enabled, 3s lockout between state changes. Rank 2 at selection MOBA25, rank 3 at MOBA27 (effective L2 58). Supersedes pending numeric adaptation in 184. Holy Armor key 1 unchanged; decisions 153/156/157 remain binding, exact retail upkeep unresolved. Sanctuary decisions 131/132 remain binding. Structured/runtime sync pending.


### Decision 186 — Preserve combat skill operation type (owner correction)
Owner identified unintended active-buff-to-toggle conversions. Thrill Fight and Majesty must be timed active buffs, not manually reversible toggles; retain auxiliary key 2 in their respective lineages, approved modifiers and activation costs. Suspend indefinite duration and 3s toggle lockout in decisions 136/181/184/185; duration/reuse to be reviewed individually before implementation. Preserve commitment to penalties for buff duration, subject to existing external dispel/death rules. Audit all Human and Dark Fighter skills against original operation type; flag unintended conversions to toggles/passives, including Reflect Damage and Focus Chance, and review individually. Explicitly approved adaptations (e.g. triggered Lionheart) are not silently reverted. Auxiliary bar supports active buffs and toggles. Structured/runtime sync and full audit pending.


### Decision 187 — Thrill Fight timed commitment (owner approved)
Warlord/Dreadnought selected Thrill Fight is an active buff on auxiliary key 2, duration 30s, cooldown 60s from activation, no voluntary cancellation, no recurring MP. Preserve +5%/+10% attack speed, -20% movement speed, activation MP 21/25, rank 1 at MOBA25 and rank 2 at26. Focus Attack remains independent auxiliary key 1 toggle. Supersedes indefinite toggle and 3s lockout in 136/181; external dispel/death and eligible Skill Mastery follow existing rules. Structured/runtime sync pending.


### Decision 188 — Majesty timed commitment (owner approved)
Paladin/Phoenix Knight selected Majesty is an active buff on auxiliary key 2, duration 30s, cooldown 60s from activation, no voluntary cancellation or recurring MP. Preserve P.Def +7/11/15%, P.Atk -7/11/15%, no Evasion penalty, activation MP 10/18/27, rank 2 at MOBA25 and rank 3 at27. Holy Armor key 1 unchanged. Supersedes indefinite toggle and 3s lockout in 184/185. Structured/runtime sync pending. Next review Reflect Damage under decision 186.


### Decision 189 — Snipe timing recalibration (owner approved)
Hawkeye/Sagittarius selected Snipe duration 15s, cooldown 60s from activation. Preserve decision 143 otherwise: 2s cast, mandatory immobility, no voluntary cancellation, original bonuses, bow requirement, hold D and independent Rapid Shot cooldown. Supersedes 120s/180s timing only. Reflect Damage review remains pending. Structured/runtime sync pending.


### Decision 190 — Reflect Damage active buff (owner approved)
Dark Avenger/Hell Knight selected Reflect Damage (86) is an active buff on auxiliary key 1, duration 60s, cooldown 90s from activation, no voluntary cancellation or recurring MP. Preserve original reflection 10/15/20%, melee basic attacks only, no mitigation or recursive reflection. Source initial MP 4/5/5 plus completion MP 14/17/19; exact handler semantics pending. Preserve source rank acquisition and existing progression mapping. Supersedes permanent passive adaptation. Structured/runtime sync pending. Next review Focus Chance.


### Decision 191 — Focus Chance active buff (owner approved)
Treasure Hunter/Adventurer selected Focus Chance (356) is an active buff on auxiliary key 1, duration 30s, cooldown 60s from activation, no voluntary cancellation or recurring MP. Preserve 36 MP, 2s cast, dagger requirement, single rank, positional multipliers front .7/side 1.3/rear 1.6 applied to Blow success per prior approved adaptation (source XML modifies rCrit). Supersedes permanent passive adaptation. Structured/runtime sync pending. Continue operation-type audit.


### Decision 192 — Hawk Eye timed buff (owner approved)
Existing Hawkeye/Sagittarius level-25 Hawk Eye talent (131) is an active buff on auxiliary key 1, duration 30s, cooldown 60s from activation, no voluntary cancellation or recurring MP. Preserve original accuracy +6/8/10, P.Def -10% at all ranks, activation MP 18/22/27 and 1.5s cast. Preserve talent exclusivity and existing main kit; no new talent. Source rank acquisition mapping and structured/runtime sync pending.


### Decision 193 — Deflect Arrow active buff (owner approved)
Human Knight and descendants selected level-15 Deflect Arrow (112) is an active buff on auxiliary key 3, duration 60s, cooldown 90s from activation, no voluntary cancellation or recurring MP. Preserve bowWpnVuln .84/.76/.68/.60, MP 11/14/19/22, 1.5s source cast, approved rank mapping (MOBA15/16/22/24). Supersedes permanent passive in 174. Structured/runtime sync pending.


### Decision 194 — Judgment critical damage suppression (owner approved)
Dark Avenger/Hell Knight selected Judgment (401) remains incorporated into Shield Stun/Shield Slam, replacing previous incoming critical vulnerability with outgoing enemy critical damage reduction: source cAtk multipliers .75 ranks1–5, .70 ranks6–9, .65 rank10, duration 30s. No additional Judgment direct damage, MP cost or slot. Source effectPower40 and MEN resistance; exact application formula and rank acquisition mapping pending. Structured/runtime sync pending.


### Decision 195 — Esprit specialization (owner approved)
Selected Esprit (171) adds 100% of natural HP/MP regeneration contribution, preserving running predicate including combat. Source per 3s tick HP 2.5/3/3.5/4/4.5/5/5.5/6 and MP .8/.9/1/1.1/1.2/1.3/1.4/1.5; continuous rates divide by 3. Treasure Hunter/Adventurer level25 and Sagittarius level35 talent eligibility unchanged. Exact acquisition mapping and repeated-selection interaction pending; structured/runtime sync pending.


### Decision 196 — Skill Mastery specialization (owner approved)
Level35 Skill Mastery talent adds 100% of natural skillMastery contribution (source stat +2 becomes +4 total), preserving STR-based proc formula and all previously approved eligibility rules. Reference human baseline 3% becomes 6%; no guaranteed reset, no doubled hard CC duration, exclude ultimates, toggles, persistent summons and resurrection. Applies to Duelist, Dreadnought, Adventurer and Sagittarius. Structured/runtime sync pending.


### Decision 197 — Wisdom specialization (owner approved)
Level35 Wisdom (328) talent adds 100% of natural resistance contribution, changing source rootVuln, sleepVuln and derangementVuln multipliers from .8 to .6 total. Preserve original categories and application formula; no direct duration reduction. All six Human Fighter third classes eligible. Structured/runtime sync pending.


### Decision 198 — Health specialization (owner approved)
Level35 Health (329) talent adds 100% of natural resistance contribution, changing source bleedVuln and poisonVuln multipliers from .8 to .6 total. Preserve original categories and application formula; no maximum HP bonus or direct duration reduction. Duelist, Dreadnought, Phoenix Knight and Hell Knight eligible. Structured/runtime sync pending.


### Decision 199 — Cumulative Shield Mastery (owner approved)
Phoenix Knight may select Shield Mastery (153) at both level15 and level35. Each adds 100% of natural contribution, cumulative +200%; source multipliers 1.5/1.7/1.85/2 become 2.5/3.1/3.55/4 with both selections. Preserve shield eligibility, direction, DEX, set and bow modifiers, probability bounds and shield defense unchanged. Structured/runtime sync pending.


### Decision 200 — Magic Resistance specialization (owner approved)
Hell Knight level35 Magic Resistance (147) adds 100% of natural flat M.Def contribution, preserving original ancestry and rank progression. Source 51 ranks +19 to +140; at rank51 total contribution +280. Exact acquisition mapping verification and structured/runtime sync pending.


### Decision 201 — Acrobatic Move specialization (owner approved)
Adventurer level35 Acrobatic Move (225) adds 100% of natural flat evasion contribution, preserving running predicate and additive synergy with Boost Evasion. Source ranks +4/+5/+6 become +8/+10/+12 while running. No bonus while stationary. Exact acquisition mapping and structured/runtime sync pending.


### Decision 249 — Restore original Guard Stance (owner directed)
Restore Guard Stance (288) as a personal manual auxiliary toggle in Human Knight and Shillien Knight lineages, replacing the invented collective damage-redirection mechanic. Preserve Human Knight MOBA10 adaptation and inherit through Paladin/Dark Avenger and descendants; Shillien Knight natural acquisition C6 43. Use auxiliary 4 for Human Knight lineage (3 already reserved for Deflect Arrow), auxiliary 3 for Shillien Knight lineage (4 Defense Aura, 2 Attack Aura). No displacement or compaction. Tap on/off, continuous MP upkeep, auto-off on insufficient MP; source C6 P.Def +121.8/161.1/212.1/256.5, shield block chance x1.5, upkeep every 5s; exact MP handler and adapted rank progression pending. Human Knight E becomes vacant until branch-specific acquisition. Remove collective radius, ally outlines, redirection and overlap mechanics. Defense Aura remains independent. Shield Fortress decision 248 remains pending. Structured/runtime synchronization and generator checks pending.


### Decision 248 — Shield Fortress fusion (owner approved, amended option A)
At natural Shield Fortress (322) acquisition, evolve Guard Stance (288) into Shield Fortress on the existing auxiliary binding. One manual toggle retains personal P.Def, shield block chance and shield defense bonuses. Sum both original skills' activation MP costs and recurring MP costs at their applicable ranks, preserving the 5-second upkeep cadence; no free defensive bonus or discounted upkeep. Auto-off on insufficient MP. Defense Aura remains independent. Apply the same evolution to Human lineages naturally eligible for Shield Fortress, without granting it to ineligible classes. Exact cost-handler semantics and balance validation pending. Structured/runtime synchronization pending.


### Decision 254 — Independent Tap/Hold cooldowns (global owner correction)
Tap and Hold share only a physical input slot, never a cooldown. Each distinct skill retains independent cooldown, MP cost, availability and execution checks. Default UI displays the primary (Tap) skill icon and its own radial opacity cooldown overlay. Holding switches display to the secondary skill icon and its own cooldown overlay; execute only if that skill is available, otherwise display its cooldown without execution. On release restore primary icon; both timers continue independently regardless of display. Supersedes all previous shared-slot cooldown statements globally, including Human and Dark Fighter lineages, without changing explicitly fused single skills or shared resource pools. Recalculate Life Leech talent balance without Freezing Strike cooldown contention. Structured/runtime synchronization and UI/input tests pending.


### Decision 256 — Global scope clarification (owner confirmed)
Shared/Unique architecture applies to ALL class trees and races, not only Rogue. Maintain canonical shared skill/effect/talent/control definitions, archetype inheritance and explicit racial/class eligibility, additions, exclusions and overrides. Shared does not imply universal acquisition; preserve pinned Interlude source ranks, conditions and approved MOBA adaptations. Support partially shared abilities and exclusive archetypes without artificial equivalence. Audit existing Human and Dark Elf trees before further racial review; preserve prior approved decisions except explicit owner corrections, surface conflicts for review. Migrate structured records and generators, validate resolved class trees against source and approved design before runtime integration. Architecture migration pending; illustrative archetype taxonomy is not final.


### Shared migration — canonical identity and legacy audit (2026-12-19)
All twelve family records are catalogued; this does not approve their gameplay kits. The design-only `tools/design/shared_registry.py` recomputes all 89 source ancestry chains (13,798 direct source rows; 35,664 inherited class/skill/rank pairs), validates a partial 11-ID scoped policy overlay and emits a reproducible legacy Fighter audit. 602 source identity keys are distinct; seven same-name groups remain separate. The audit covers 27 legacy classes: 19 explicit policy conflicts, three repeated talent ID candidates and six outside-source-ancestry records requiring review (possibly intentional adaptations). No automatic replacement or grant. Corrected migrated Lethal precedence (54–57), independent Warlord auxiliary bindings (182/187) and Shadows contract (217–225/254). Ten focused tests and --check pass. Next: reconcile legacy active/passive/talent rows against the latest approved Human/Dark Elf decisions and extend the scoped policy overlay; identify effect-family equivalence and unresolved replacement choices; only then integrate/check playable generators in the sibling Unity repository. No runtime changes or new gameplay decisions.


### Shared migration — Fighter conflict dispositions (2026-12-19)
`Shared/fighter-reconciliation-rules.json` and generated `fighter-reconciliation-audit.json` now classify the legacy findings without rewriting the legacy gameplay inputs. Added latest decision 154 (global Relax/Vital Force exclusion) and 159/168 (level 5 Tattoo, no class talent); restored scoped natural-only starter policies for Dark Fighter aura buffs and Shadow Sense. Registry now has 16 policy IDs; 47 audit findings classified, including 16 legacy Relax passive rows, six obsolete starter choices (also represented by overlapping findings), three explicit active exclusions, three approved source-ancestry adaptations and two superseded repeat findings. Recovered complete approved talent sets for Bladedancer (231), Shillien Templar (253) and Spectral Dancer (237/238) using namespaced migration keys for authored non-source talents. Twelve natural-only talent vacancies plus Phoenix Knight repeated Shield Mastery allocation remain open, not invented. Both deterministic --check commands and 17 targeted tests pass. Next: resolve actual replacement decisions, audit Rogue auxiliary/evolution conflicts and advanced defensive variants, then integrate verified playable generators. No new gameplay decision or Unity change.


### Shared migration — Fighter pending review docket (2026-12-19)
The generated `Shared/fighter-review-docket.json` covers all 13 pending talent issues across eight classes. Screened candidates by actual source ancestry, existing passive classification, prior talent offers, exclusion policies and reviewed weapon compatibility; source-only candidates are separate, no selections made. Rogue control review now distinguishes four conflict groups and corrects the erroneous assertion that decision 226 approved an Assassin D pair (it only approved Bladedancer/Spectral Dancer). Accuracy .2 is an upkeep coefficient, not a flat charge. Advanced defensive evidence identifies Vengeance on Human knight descendants as a consistency review, Sonic Barrier as a separate invincibility review and Ultimate Escape source ID as unverified; only previously approved exclusions applied. First proposed owner decision: retain shared level-15 Shield Mastery for Knight/Phoenix Knight or retain the level-35 version and revise shared eligibility; recommend level 15 and review a distinct replacement at 35. No replacement chosen. All three deterministic --check commands and 23 targeted tests pass. No playable generator, runtime change or new gameplay decision.


### Decision 257 — Phoenix Knight Shield Mastery tier (owner approved, option A)
Retain Shield Mastery (153) as the shared Human Knight level-15 talent under decision 172, inheriting a selected specialization through descendants. Remove the duplicate level-35 selectable Shield Mastery from Phoenix Knight (90). Preserve natural passive acquisition and block-rate specialization, not shield defense. The cumulative double selection in decision 199 is superseded by 234/257. No replacement for the level-35 choice is approved yet; Wisdom and Health remain natural only under 232. Do not remove natural mastery or alter shield formulas. Structured reconciliation now records the approved tier allocation; legacy generated rows, playable generator and runtime synchronization remain pending.

Next proposal (not approved): use Knighthood (429) as one Phoenix Knight level-35 talent by reusing the separate armor/shield-defense specialization approved for Shillien Templar in 253. Existing pinned acquisition records and passive classification confirm natural Phoenix Knight eligibility. It is distinct from the level-15 shield-block mechanic; no numerical change proposed outside the shared approved characterization. Three tier-35 choices still need selection. All three deterministic --check commands and 24 targeted tests passed; no Unity or legacy roster changes.


### Decision 258 — Phoenix Knight Knighthood (owner approved, option A)
Add Knighthood (429) as one level-35 Phoenix Knight (90) talent using the same approved specialization as Shillien Templar (253): double the natural P.Def and shield-defense contribution, preserve the heavy-armor and equipped-shield predicates, and do not modify shield block rate. Preserve natural eligibility and rank progression. Shield Mastery remains a distinct shared level-15 talent under 257; no duplicate. This fills one of the three vacated level-35 choices; two remain unfilled. The audit links the choice to the retired duplicate Shield Mastery for traceability, not positional ordering. Balance validation, legacy generated row and runtime synchronization pending.

Next proposed decision (not approved): Magic Resistance (147) as another Phoenix Knight level-35 choice, reusing the existing 200/206 natural M.Def specialization. Pinned source ancestry confirms eligibility; it is distinct from physical/shield defense and block chance. 12 talent issues remain; 24 targeted tests and three deterministic checks pass. No Unity runtime change.


### Decision 259 — Phoenix Knight Magic Resistance (owner approved, option A)
Add Magic Resistance (147) as a level-35 Phoenix Knight (90) talent by reusing the approved specialization in decisions 200 and 206: add 100% of the natural flat M.Def contribution, retaining natural eligibility and rank progression, not doubling the whole character stat. It is distinct from Knighthood physical/shield defense (258) and Shield Mastery block chance (257). Two of three level-35 talent alternatives now approved; the final alternative remains pending. Natural Wisdom and Health remain unchanged, not selectable. Balance validation, legacy generated row and runtime synchronization pending.

Next proposed decision (not approved): Sword Blunt Mastery (217), reusing the offensive natural-contribution specialization already reviewed for Shillien Knight under 208. Source ancestry and the reviewed sword/blunt weapon predicate support a distinct offensive build option. Eleven talent issues remain; 24 targeted tests and all three deterministic checks pass. No Unity change.


### Decision 260 — Phoenix Knight Sword Blunt Mastery (owner approved, option A)
Add Sword Blunt Mastery (217) as the final level-35 Phoenix Knight (90) talent by reusing the approved Shillien Knight specialization in 208: add 100% of natural flat P.Atk contribution, preserving sword/blunt equipment predicate, actual ancestry and rank progression. Do not double total P.Atk. Phoenix Knight level-35 mutually exclusive choices are now Knighthood (429), Magic Resistance (147) and Sword Blunt Mastery (217). Shield Mastery remains level 15 only; Wisdom and Health remain natural only. All three talent choices approved; this does not complete active control, balance, playable generation or runtime review.

Next proposed decision (not approved): Hell Knight level-35 Knighthood (429), reusing the already approved natural armor/shield-defense specialization in 253/258. Hell Knight has natural eligibility and retains its existing Magic Resistance. Ten replacement issues remain across seven classes. All three deterministic --check commands and 24 tests pass. No Unity change.


### Decision 261 — Hell Knight Knighthood (owner approved, option A)
Add Knighthood (429) as a level-35 Hell Knight (91) talent by reusing the shared specialization approved for Shillien Templar and Phoenix Knight (253/258). Double the natural P.Def and shield-defense contribution, preserving heavy armor and equipped shield predicates, natural ranks and distinct Shield Mastery block-rate mechanics. Retain the existing Magic Resistance talent (200). The final level-35 alternative remains pending. Wisdom and Health stay natural only. Balance, playable generator and legacy runtime synchronization pending.

Next proposed decision (not approved): Hell Knight level-35 Sword Blunt Mastery (217), reusing the same offensive natural contribution under 208/260. Eligibility and matching weapon predicate checked. Nine replacement issues remain, seven affected classes. All three deterministic checks and 24 tests passed. No Unity change.


### Decision 262 — Hell Knight Sword Blunt Mastery (owner approved, option A)
Add Sword Blunt Mastery (217) as the final level-35 Hell Knight (91) talent, reusing the specialization approved in 208/260: add 100% of natural flat P.Atk contribution, preserving sword/blunt predicate and natural rank progression without doubling total P.Atk. Hell Knight level-35 mutually exclusive choices are Magic Resistance (147), Knighthood (429) and Sword Blunt Mastery (217). Preserve earlier Shield Mastery and natural Wisdom/Health. All three choices approved; control review, balance and playable generator/runtime sync remain pending.

Next proposal (not approved): Duelist level-35 Dual Weapon Mastery (144), reusing the Bladedancer natural dual-sword P.Atk specialization from 208/231. Source ancestry and reviewed weapon predicate support eligibility. Eight replacement issues remain across six classes; all three deterministic checks and 24 tests pass. No Unity change.


### Decision 263 — Duelist Dual Weapon Mastery (owner approved, option A)
Add Dual Weapon Mastery (144) as a level-35 Duelist (88) talent, reusing the specialization in 208/231 approved for Bladedancer: add 100% of the natural flat P.Atk contribution, retaining dual-sword equipment predicate and actual natural rank progression. No whole-stat multiplier. Preserve Skill Mastery, natural Wisdom and Health; one tier-35 alternative remains pending. The shared rule is referenced by both archetype records. Balance, playable generator and runtime synchronization pending.

Next proposal (not approved): Duelist's final level-35 choice, Heavy Armor Mastery (231) versus Light Armor Mastery (227). Each proposal specializes the natural flat P.Def only, preserving its armor predicate and natural evasion if applicable. Distinct source IDs remain separate from the previously reviewed Dark Elf mastery IDs. Seven talent issues remain. All three deterministic checks and 24 tests pass. No Unity change.


### Decision 264 — Gladiator/Duelist adaptive Armor Mastery (owner approved, revised option C)
Preserve both light and heavy armor choices in the Gladiator/Duelist lineage. The final level-35 Duelist (88) talent is one adaptive Armor Mastery specialization referencing natural Light Armor Mastery (227) and Heavy Armor Mastery (231). Add 100% of the qualifying natural flat P.Def contribution according to equipped armor profile; retain natural evasion without amplification and all original armor eligibility predicates. Never stack both specialization bonuses, never force an armor type at talent selection. Natural source IDs and rank progression remain distinct; the namespaced design key represents one selectable talent, not a third source skill. Mixed/ambiguous equipment classification remains a generator validation item, not an authorization to stack. Duelist level-35 choices: Skill Mastery, Dual Weapon Mastery and combined Armor Mastery. Balance and playable generator/runtime synchronization pending.

Next proposal (not approved): reuse the same adaptive Armor Mastery on Dreadnought (89), which also supports both light and heavy armor and both natural source IDs. Six talent vacancies remain across five classes. The reconciliation validator preserves compound identities, checks eligible components and non-stacking definition; 25 tests and all three deterministic checks pass. No Unity change.


### Decision 265 — Dreadnought adaptive Armor Mastery (owner approved, option A)
Reuse the one selectable adaptive Armor Mastery specialization from decision 264 for Dreadnought (89), which naturally supports Light Armor Mastery (227) and Heavy Armor Mastery (231). Apply only the qualifying equipped armor's natural flat P.Def specialization, preserve natural evasion/ranks/predicates, never stack both bonuses and do not lock the player to an armor type. Retain Skill Mastery and earlier Polearm Mastery; one level-35 choice remains. No new numerical tuning or gear classification rule. Balance, generator and runtime integration pending.

Next proposal (not approved): Dreadnought level-35 Final Frenzy (290), specializing its existing approved progressive low-HP natural P.Atk contribution (30), with no change to threshold/curve and no whole-stat multiplier. Five talent issues remain across five classes. All three deterministic checks and 25 tests pass. No Unity change.


### Decision 266 — Dreadnought Final Frenzy (owner approved, option A)
Add Final Frenzy (290) as the final level-35 Dreadnought (89) talent. Add 100% of the existing natural progressive low-HP P.Atk contribution under decision 30, at the same current HP and actual eligible rank. Do not alter the trigger threshold, curve, recovery behavior or whole-character P.Atk; exact natural curve and numerical balance remain pending. Distinct conditional effect from earlier Polearm Mastery. Dreadnought level-35 choices are Skill Mastery, adaptive Armor Mastery and Final Frenzy; natural Wisdom/Health unchanged. Playable generator and runtime synchronization pending.

Next proposal (not approved): Sagittarius level-35 Archery (431). Existing natural source evidence identifies bow attack and basic-attack range contributions; propose specializing each by +100% of natural contribution, preserving separate Long Shot and cast ranges. Four talent issues remain across Sagittarius, Adventurer, Ghost Hunter and Ghost Sentinel. All three deterministic checks and 25 tests pass. No Unity change.


### Decision 267 — Global no talent range amplification and Sagittarius Archery (owner approved, revised option C)
Globally prohibit amplification of attack or skill cast range through talent specialization. Preserve natural range contributions and inherent source predicates; no artificial range compression. Archery (431) is approved as Sagittarius (92) level-35 talent with +100% of only the natural bow P.Atk contribution; preserve its natural range contribution unchanged. Retain Skill Mastery and Esprit. Long Shot (113) is natural only: retire the extra-range talent specialization previously approved for Phantom Ranger/Ghost Sentinel under decision 209; do not remove natural ranks or baseline archer range. Phantom Ranger level-25 replacement remains pending. Natural range preservation in decision 209 remains binding; only its amplified talent clause is superseded. Existing Snipe's intrinsic temporary range effect as a talent-unlocked active buff requires separate explicit review; no automatic rewrite. Balance and playable generator/runtime synchronization pending.

Next proposal (not approved): Phantom Ranger (37) level-25 Critical Power (193) instead of Long Shot. Verified Assassin ancestry and passive classification support eligibility; the legacy Phantom Ranger passive list omits it, so explicit migration review is needed. Reuse the approved Abyss Walker flat critical damage contribution specialization under 211 without extra range or critical chance. Four talent vacancies remain, since Sagittarius is reconciled and the Long Shot vacancy is newly opened. 26 tests and all three deterministic checks pass. No Unity change.


### Decision 268 — Phantom Ranger Critical Power (owner approved, option A)
Replace the retired level-25 Long Shot talent with Critical Power (193) in Phantom Ranger (37), retained by Ghost Sentinel (109). Reuse decision 211: add 100% of the natural flat physical basic-attack critical damage contribution, preserving actual eligible rank progression and predicates; no extra critical chance, Blow success, lethal probability or range. Pinned Assassin ancestry supports natural eligibility; recover the missing legacy passive reference during generator migration without granting earlier ranks. Bow Mastery and Light Armor Mastery remain the other level-25 choices. Natural Long Shot and natural range remain unchanged under 267. Shared effect definition applies to both Abyss Walker and Phantom Ranger; no new numeric tuning. Balance and legacy/playable generator/runtime synchronization pending.

Next proposal (not approved): Adventurer (93) level-35 Dagger Mastery (209), reusing the natural dagger P.Atk specialization reviewed for Abyss Walker under 208; avoids overlapping Focus Chance's existing Blow-success effect. Three legacy talent vacancies remain. All three deterministic checks and 26 tests pass. No Unity change.


### Decision 269 — Adventurer Dagger Mastery (owner approved, option A)
Add Dagger Mastery (209) as level-35 Adventurer (93) talent by reusing the approved Abyss Walker specialization in 208: add 100% of the natural flat dagger P.Atk contribution, preserve weapon predicate and actual source rank progression, no whole-stat or Blow/Lethal probability multiplier. Adventurer level-35 choices are Skill Mastery, Acrobatic Move and Dagger Mastery. Natural Wisdom, other natural passives and prior Focus Chance specialization remain unchanged. This completes the reviewed level-35 talent set, not the ongoing Rogue controls/balance/playable generator/runtime review.

Next proposal (not approved): Ghost Hunter (108) level-35 Assassination (432), amplify only the natural Blow success contribution; preserve natural dagger P.Atk unchanged because Dagger Mastery is already offered in tier 25. No Lethal-proc bonus or guaranteed success. Two previous legacy talent vacancies remain, Ghost Hunter and Ghost Sentinel. All three deterministic checks and 26 tests pass. No Unity change.


### Decision 270 — Ghost Hunter Assassination (owner approved, option A)
Add Assassination (432) as level-35 Ghost Hunter (108) talent. Specialize only its natural Blow success contribution by adding 100% of that contribution, preserving applicable skill/weapon predicates, probability bounds and natural rank eligibility. Do not double the whole probability, grant guaranteed Blow success, amplify Lethal probability, change range or increase its natural dagger P.Atk contribution. Dagger Mastery and Critical Power remain distinct tier-25 choices. Ghost Hunter level-35 choices are Skill Mastery, Acrobatic Move and Assassination. Natural Wisdom unchanged; exact formula and balance validation, legacy generator and runtime sync pending.

Next proposal (not approved): Ghost Sentinel (109) level-35 Shadow Sense (294), specialize the already approved stealth Accuracy contribution from +3 to +6 while preserving the 3-second post-stealth window (204/205). Natural ancestry verified; legacy passive reference missing. No added stealth capability, range or duration. Avoid Archery specialization duplicating earlier Bow Mastery attack contribution. One legacy talent vacancy remains. All three deterministic checks and 26 tests pass. No Unity change.


### Decision 271 — Ghost Sentinel Shadow Sense talent rejected (owner approved option B)
Do not select Shadow Sense (294) for Ghost Sentinel (109) at level 35. Preserve the natural Shadow Sense passive approved in 204/205 (+3 Accuracy during stealth and for three seconds after exit); no additional stealth capability or change to natural effect. Keep Skill Mastery and Acrobatic Move as the two approved level-35 choices, leaving the third vacancy open. Investigate another distinct specialization under 234 and the global prohibition on talent range amplification in 267. No playable grant or balance tuning authorized.

Next proposal #272 (not approved): authored Fatal Counter Mastery for Ghost Sentinel at level 35, linked to the existing Hold W Fatal Counter (314). Reduce only the skill's MP cost by 20% (proposed multiplier 0.8); preserve its damage/HP curve, availability at any HP, lack of HP cost, bow predicate, cast/attack range, cooldown and input binding. Archery's P.Atk specialization would repeat the previously offered Bow Mastery contribution; extra talent range is prohibited. This is a proposal only, not a replacement or gameplay grant. One talent vacancy remains. All three deterministic checks and 26 tests pass. Legacy/playable generator, balance and runtime integration pending.


### Revised proposal #272 — Fatal Counter Mastery (pending owner selection)
Owner directed that the talent increase damage rather than reduce MP consumption. Supersede the prior proposed 20% MP reduction; no change to the base skill or approved talent offers. All alternatives preserve MP cost, HP-at-release evaluation, absence of HP cost, cooldown, range, bow eligibility, other skills and lethal probability. A (recommended): multiply only Fatal Counter's existing missing-HP damage bonus by 1.50, preserving base damage. B: multiply that bonus by 1.25, preserving base damage. C: multiply total Fatal Counter skill damage by 1.20 at all HP values. These are candidate tuning values only, not approved decisions. Validate the underlying damage/HP curve and damage ordering in playtests before final balance. Ghost Sentinel's third level-35 choice remains unresolved; 26 tests and all three deterministic checks pass.


### Decision 272 — Ghost Sentinel Fatal Counter Mastery (owner approved revised option A)
Add authored selectable Fatal Counter Mastery (`talent:fatal-counter-mastery`, linked to existing Fatal Counter 314 on Hold W) only at Ghost Sentinel (109) level 35. Multiply the existing missing-HP damage bonus component by 1.50; base damage unchanged. Evaluate caster HP at release, preserve any-HP usability, bow predicate, MP cost, absence of HP cost, independent cooldown, range, other skills, and existing lethal eligibility. Do not multiply total final damage, confer an extra action, duplicate Bow Mastery or amplify range. The MP reduction proposal is superseded. Skill Mastery, Acrobatic Move and Fatal Counter Mastery are the final reviewed tier-35 options. Natural Wisdom and Shadow Sense remain unchanged. Actual curve, damage ordering and playtest balance, playable generator and runtime integration pending.

The legacy talent vacancy reconciliation now has 0 outstanding vacancies, 14 individually approved replacements and 48 classified historical findings. All three deterministic checks and 27 tests pass. This does not certify the whole fighter design or Unity runtime. Next proposal #273 (not approved): Hawkeye/Sagittarius Snipe (313) presently selected at tier 25, triggered on Hold D, 15s duration/60s cooldown/2s cast and mandatory immobility; +300 attack range conflicts with global no talent range amplification rule 267. Option A (recommended): keep talent-gated Snipe, remove only its additional attack range, preserve other approved effects. Option B: make Snipe a natural class active with its original intrinsic range and later review a distinct replacement talent for its now-vacant tier-25 offer. Do not change Snipe until the owner selects. Advanced defensive variants and inherited Rogue bindings remain pending.


### Decision 273 — Hawkeye/Sagittarius Snipe without extra range (owner approved option A)
Keep Snipe (313) as a level-25 selectable active talent for Hawkeye (9), inherited by Sagittarius (92), on Hold D. Remove only the +300 basic attack range effect; additional attack and skill cast range are both zero. Preserve natural archer range including Long Shot and Archery. Keep previously approved P.Atk, Accuracy and Critical Rate effects, bow requirement, MP cost and rank progression, 2s cast, 15s duration, 60s cooldown, independent cooldown from Rapid Shot, mandatory immobility, permitted attacks/skills and no voluntary cancellation. Supersede only the range portion of decisions 143 and 189; apply global rule 267 without an exception. Source evidence retained unchanged. No alternative talent or additional action approved; balance and playable generator/runtime integration pending.

Next proposal #274 (not approved): review Vengeance (368) on Phoenix Knight (90, D) and Hell Knight (91, R) against the Ultimate Defense exclusion in 230; its existing defense-family self-buff includes immobility and exceptional defensive bonuses, with separate nearby taunt. A (recommended): exclude Vengeance on both Human tanks, preserve existing Q Hate and approved Sanctuary/Lionheart interactions, review each vacated skill slot separately. B: adapt Vengeance as a pure area taunt without extreme defensive self-buff or immobilization; timing/targeting requires subsequent review. Shillien Templar exclusion (252) remains binding either way. No automatic replacement, no rule change until approval. Legacy talent vacancy count stays zero; 27 tests and all three deterministic checks pass. Rogue binding and other advanced defensive reviews remain pending.


### Revised proposal #274 — dedicated ultimate review (pending owner selection)
Owner distinguished early Ultimate Defense/Ultimate Evasion from late class-defining ultimate abilities and requested a later dedicated review for each class's ultimate. Option C (recommended): defer Vengeance and other advanced ultimate-style effects, including Duelist Sonic Barrier, to that review; keep existing Human Vengeance configuration provisional and unchanged meanwhile. Note that Hell Knight Vengeance occupies R but Phoenix Knight Vengeance occupies D, with a separate R. Review every class's ultimate identity, availability, effects, timings, counterplay, talent interactions and cross-class balance, without assuming current ultimate effects are final. Existing UD/UE global exclusions and explicit Shillien Templar Vengeance exclusion remain binding. Options A/B from the initial proposal remain alternatives, not approved. No new abilities, effects, tuning or implementation approved. All three deterministic checks and 27 tests pass.


### Decision 274 — Dedicated review of class ultimates (owner approved revised option C)
Distinguish early ordinary defensive skills from late class-defining ultimate abilities. Retain existing Human Vengeance (368) provisionally and defer final design and tuning to a dedicated review of every class's ultimate, including advanced defensive variants such as Sonic Barrier (442). Hell Knight (91) uses Vengeance on R, while Phoenix Knight (90) uses it on D and has a separate R; review those contexts individually rather than assuming both are ultimates. Assess class identity, availability, bindings, effects, duration, cooldown, counterplay, internal synergies and cross-class balance. Preserve global UD/UE exclusions (230) and the explicit Shillien Templar Vengeance exclusion (252); no new skills, reinstatements, numeric tuning or slot changes approved. Ultimate Escape source identity remains unverified. Existing ultimate designs are provisional until the dedicated review; do not mark fighter design or runtime complete.

Next proposal #275 (not approved): resolve Human Rogue auxiliary 1 conflicts for Accuracy (256) and selected Focus Chance (356) on Treasure Hunter/Adventurer or Hawk Eye (131) on Hawkeye/Sagittarius. A (recommended): retain standard Accuracy auxiliary 1; move the class-specific selected buff to auxiliary 3 in each branch. B: retain the selected class-specific buff on auxiliary 1; use auxiliary 3 for Accuracy as a class-specific exception. Input only, no effect, stack, talent gate, MP or natural unlock change approved. Four Rogue conflict groups remain; 27 tests and all three deterministic checks pass. Legacy/playable generator and Unity sync pending.


### Decision 275 — Shared Accuracy and Human Rogue auxiliary inputs (owner approved option A)
Reserve auxiliary 1 for Accuracy (256) wherever eligible, including the reviewed Rogue lineage. In the Human dagger branch Treasure Hunter (8)/Adventurer (93), move selected Focus Chance (356) from auxiliary 1 to 3. In Hawkeye (9)/Sagittarius (92), move selected Hawk Eye (131) from auxiliary 1 to 3. Supersede only the input assignments of 191/192; preserve their existing selected talent gates, effects, timing, MP costs, weapon predicates and talent exclusivity. No new availability, effect stacking rule, passive conversion, talent allocation or dynamic slot compaction approved. Accuracy unlock/eligibility migration and Vicious Stance conflicts remain separate; other class paths unchanged. Human Rogue auxiliary 1 conflict groups resolved; generator/runtime pending.

Next proposal #276 (not approved): Assassin (35) and descendants (36,37,108,109) inherit Attack Aura (77) on auxiliary 2, which conflicts with proposed shared Vicious Stance (312) on auxiliary 2. A (recommended): preserve Vicious Stance 2 where eligible and move Attack Aura to auxiliary 3 only in the Assassin lineage, explicitly at promotion; Accuracy 1, Defense Aura 4. B: preserve inherited Attack Aura 2 and assign Vicious Stance 3 only in Assassin lineage. Input only; preserve effects and do not infer unlocks or alter other Dark Fighter paths. Two Rogue input conflict groups remain; 27 tests and all three deterministic checks pass. No Unity change.


### Decision 276 — Assassin auxiliary inputs (owner approved option A)
For Assassin (35) and its descendants (36,37,108,109), reserve Accuracy (256) auxiliary 1 and Vicious Stance (312) auxiliary 2 when eligible; move inherited Attack Aura (77) to auxiliary 3 at Assassin promotion, preserving Defense Aura (91) auxiliary 4. This explicit class override supersedes the Attack Aura auxiliary-2 assignment only for the Assassin lineage; Dark Fighter starter and other paths retain their approved bindings. Preserve effects, costs, talent/skill eligibility, natural aura acquisition and no dynamic compaction. No new skills or unlocks authorized by this input decision. All three auxiliary conflict groups resolved; main-bar conflict remains. Generator/runtime pending.

Next proposal #277 (not approved): reconcile first-profession Rogue (7) and Assassin (35) Q/W weapon-specific bar. A (recommended): Q Mortal Blow, Hold Q Bleed (Human Rogue only); W Power Shot, Hold W Stunning Shot (both paths). B: same Q; W Stunning Shot, Hold W Power Shot (both paths), preserve pre-stun Power Shot availability. Independent reuse, weapon predicates and acquisition rules unchanged. E/D and descendant kits unchanged; Rapid Shot placement/evolution remains a separate review. No Bleed grant to Assassin or Elf design approval inferred. One main-bar conflict remains; 27 tests and all three deterministic checks pass. No Unity change.


### Decision 277 — Rogue and Assassin shared weapon attack inputs (owner approved option A)
At first profession, Rogue (7) and Assassin (35) retain Q tap Mortal Blow (16, dagger) and W tap Power Shot (56, bow); add Hold W Stunning Shot (101, bow) to both when eligible. Human Rogue alone receives Hold Q Bleed (96, dagger) under the explicit direction in 256. Do not infer Bleed for Assassin or Elf approval. Preserve source rank/acquisition and weapon predicates, independent tap/hold cooldown and MP costs (254). Existing E/D and higher-class specialized kits remain unchanged; no automatic inherited slot override or additional grant. Rapid Shot placement still pending. Generator and runtime integration pending.

Next proposal #278 (not approved): Rapid Shot (99), temporary bow attack-speed self-buff, is source-eligible in Rogue/Assassin but currently approved only for Hawkeye/Sagittarius on D. A (recommended): add D tap Rapid Shot at both roots, shift Assassin Power Break (115) to Hold D; E stays unchanged. B: Human D Rapid Shot, Assassin D Power Break / Hold D Rapid Shot. C: retain existing root D layouts and do not add Rapid Shot. Preserve bow requirement and rank/acquisition predicates; no changes to specialized descendant kits, no numeric/timing tuning yet. One Rogue D conflict remains. All three deterministic checks and 27 tests pass. No Unity change.


### Owner correction associated with decision 278 — Power Break global exclusion (binding owner direction)
Power Break (115) is excluded globally, across every class and race, overriding any historical active, hold, talent, inherited or combination reference. This extends the class-specific exclusion in decision 251; retain the source identity/effect evidence for provenance only. Remove the stale Assassin D binding; D is vacant pending decision 278 on Rapid Shot. Do not alter Hex, Phantom Cubic, Freezing Strike or other independently approved abilities, and do not infer an automatic replacement. No runtime integration yet.

Revised proposal #278 (not approved): Power Break exclusion is already binding; the only outstanding decision is Rapid Shot (99). A (recommended): add bow-only Rapid Shot on D tap in both Rogue and Assassin when eligible; Hold D remains empty. B: leave D empty in both first-profession classes, retain Rapid Shot on Hawkeye/Sagittarius only. Existing descendant kits unchanged; balance/timing remains pending. Global registry audit now classifies 49 legacy findings (one new Power Break conflict, reconciled); 28 tests and all three deterministic checks pass. No Unity change.


### Decision 278 — First-profession Rapid Shot (owner approved revised option A)
Grant natural Rapid Shot (99), temporary bow-only attack-speed self-buff, on D tap in Human Rogue (7) and Assassin (35) when eligible. Hold D empty; Power Break is globally excluded by the binding owner correction associated with 278 and is not reinstated. Preserve source acquisition/rank predicates, current E skills (Dash and Freezing Strike), prior Q/W bindings (277), and existing specialized descendant layouts, including Hawkeye/Sagittarius D. Independent tap/hold rule remains binding. Numeric cast, duration, reuse and balance validation pending; no automatic extension to Elf or altered descendant grants. This resolves the final reviewed Rogue input conflict, not all skill availability or progression decisions. Generator/runtime pending.

Next proposal #279 (not approved): shared Accuracy (256) on auxiliary 1 has approved input but unresolved acquisition. A (recommended): natural toggle in Rogue and Assassin and their eligible descendants, preserving +3 Accuracy, activation MP and recurring upkeep, auto-off, and existing Warrior selected talent. B: require a selected talent in the Rogue/Assassin paths; review a replacement slot before granting. No Elf approval, new stacking semantics or effect tuning inferred. Vicious Stance availability and existing Human tier-25 talent offers require separate review. Zero unresolved Rogue input conflicts, 28 tests and all three deterministic checks pass. No Unity change.


### Revised proposal #279 — Accuracy and Vicious Stance talent milestones (pending owner selection)
Owner withdrew natural Accuracy direction before publication and requested both existing toggles as selected build choices. No prior talent changes approved. A (recommended): Accuracy level 15 in Rogue/Assassin; Vicious Stance level 25 in Treasure Hunter/Hawkeye/Abyss Walker/Phantom Ranger, retaining existing Human tier-25 Vicious Stance; four existing offers require individual replacement review. B: both level 15, mutually exclusive, retire the two existing Human tier-25 Vicious Stance offers; six choices require replacement review. C: both level 25, mutually exclusive, preserve tier 15; six choices require replacement review. Preserve auxiliary 1/2, effect/cost, one choice per tier, talent inheritance and no duplicate effect family; Warrior Accuracy and Gladiator Vicious Stance unchanged. No Elf grant, natural unlock or specific replacements authorized. Actual approved slots unchanged until selection and replacement review. 28 tests and all three deterministic checks pass.


### Decision 279 — Global level-15 Accuracy/Vicious Stance talent pair (owner approved revised option B, expanded scope)
Offer Accuracy (256) and Vicious Stance (312) as mutually exclusive selected talents at level 15, inherited by descendants, in every source-eligible playable lineage. Preserve respective auxiliary 1/2 inputs, existing effects, MP activation/upkeep, natural weapon and acquisition predicates, and one choice per tier. Neither becomes naturally available, nor may either repeat as a later talent in the same ancestry. Verified source eligibility: Warrior (1), Rogue (7), Elven Scout (22), Assassin (35), Orc Raider (45) and their descendants (23 class IDs total). Only Warrior/Rogue/Assassin currently reviewed; Elf/Orc full tree design and availability mapping still require review. Do not grant elsewhere automatically. This supersedes level-25 Vicious Stance offers in Gladiator, Treasure Hunter and Hawkeye after individual replacement review; Warrior Accuracy remains level 15. Review which existing talent to retain in Rogue, Assassin and Warrior, then replace the three vacated tier-25 offers. Eight existing choices affected across six reviewed tiers; no specific retirement or replacement chosen yet. Prior offers preserved as historical inputs until reviewed migration; no playable export or runtime change.

Next proposal #280 (not approved): Human Rogue level-15 currently offers Boost Evasion, Critical Chance and Quick Step. Required offers under 279: Accuracy and Vicious Stance. Choose one remaining existing talent: A (recommended) Quick Step, B Boost Evasion, C Critical Chance. Retire the other two only as selectable talents, preserving natural passives, source progression and effect predicates. Assassin/Warrior third choice and three level-25 replacements are separate decisions. Review docket tracks six pending tier migration groups/eight affected choices separately from the previously resolved 49 legacy findings; 28 tests and all three deterministic checks pass. No Unity change.


### Owner design direction and revised proposal #280 — Shared talent definitions and MP-toggle review (pending selection)
Owner wants shared talent identity, offered tier and eligibility defined canonically, with class references and explicit unique differences rather than replicated class choices. Owner proposes converting MP-consuming toggles to zero-MP passives to reduce input overhead, but wants to inspect all first. Pause the previous Rogue third-choice proposal (preserved under suspendedDecisionProposal). Inventory `Shared/toggle-review.json` identifies seven currently reviewed designs: Accuracy, Vicious Stance, Holy Armor, Guard Stance, Shield Fortress evolution, Riposte Stance, Focus Attack. Focus Attack's precise MP behavior is unverified; tactical single-target switch and Riposte's penalties/trigger require individual design. Timed active buffs, globally excluded recovery skills and Shot resource control are outside this toggle list. Operation-type evidence is incomplete for unreviewed trees, so do not claim exhaustive all-race inventory. A (recommended): convert five stat modifiers to passives preserving selected talent or natural acquisition gates, no MP/button, preserve Guard/Shield Fortress evolution and separately review tactical modes. B: review each candidate individually before approving conversion. No effect, gate, slot, cost or talent replacement change approved yet. 28 tests and all three deterministic checks pass.


### Decision 280 — Shared talent definitions and passive conversions (owner approved with balance amendment)
Define shared talent identity, effect, offered tier and eligibility once; class trees reference the canonical definition, with explicit unique exceptions only. Convert Accuracy (256), Vicious Stance (312), Holy Armor (197), Guard Stance (288) and Shield Fortress (322) to zero-MP passives with no manual input. Preserve selected talent gates for Accuracy/Vicious Stance (global mutually exclusive level-15 plan 279) and Holy Armor; preserve natural acquisition and equipment predicates for Guard Stance and its Shield Fortress evolution. The latter is one evolving passive, not two stacking grants. Remove activation and recurring MP costs, manual toggling and action slots; preserve unrelated abilities and no dynamic compaction. Riposte Stance (340) and Focus Attack (317) are deliberately unchanged because their tactical modes are distinct. Timed active buffs and shot-resource controls remain unchanged. Owner requires significant individual nerfs before conversion values can be exported; every old magnitude is historical baseline only, not approved passive strength. No automatic extra passive specialization multiplier. Review all five magnitudes case by case, then resume shared tier migrations. Unreviewed future trees still require operation-type audit and design review. No runtime or playable grant yet.

Next proposal #281 (not approved): Accuracy previous toggle bonus +3. Option A (recommended) +1 as a permanent selected passive (66.7% reduction); B +2 (33.3% reduction). Existing reference hit probability model has +2 percentage points per Accuracy point in the uncapped linear region, so old +3 contributes about +6 points, A +2 points, B +4 points; actual matchup caps and balance validation pending. No MP or button, preserve selection gate. Vicious Stance, Holy Armor, Guard Stance and Shield Fortress nerfs remain pending. Original Rogue third-choice proposal suspended; shared tier replacements not chosen. 50 legacy findings classified, 29 tests and three deterministic checks pass. No Unity change.


### Decision 281 — Accuracy passive balance (owner approved A)
Accuracy (256) grants +1 Accuracy, down from the historical +3 toggle (66.7% reduction), only when the shared level-15 talent is selected. No activation, recurring MP, action slot, extra multiplier or automatic natural grant. Canonical magnitude: Shared/global-design-rules.json#rules.passiveConversions.approvedMagnitudes.256. Applies once to every eligible lineage; tier replacements and runtime integration still pending. The reference hit model implies about +2 percentage points in its uncapped linear region; gameplay validation pending. Other four converted passives remain numerically unapproved.

Next proposal #282 (not approved): Vicious Stance (312), selected passive, physical basic critical hits only. Retain A (recommended) one-third of each historical flat bonus by rank (66.7% reduction) or B one-half (50% reduction), rounding nearest integer half up. Illustrative former endpoints +35/+609 become +12/+203 or +18/+305. No bonus critical chance, skill critical damage or additional multiplier; rank mapping and gameplay validation remain pending. Holy Armor, Guard Stance and Shield Fortress follow. All 29 tests and three deterministic checks pass. No Unity change.

### Decisions 281–284 — Consolidated passive balance (owner-approved revision)
Final approved analytical magnitudes supersede previous individual proposals and Accuracy +1: Accuracy (256) +2; Vicious Stance (312) 60% of the old flat basic-attack critical damage per eligible rank, rounded half up (+21 to +365); Holy Armor (197) 5%/8% Dark resistance; Guard Stance (288) 30% of original flat P.Def (36.54/48.33/63.63/76.95) and shield block chance multiplier 1.20; Shield Fortress (322) 40% of original additional shield defense (+178.4 to +224), inheriting the base without duplicated stacking. All five: zero MP, no action slot, selection/natural acquisition and source predicates preserved. Riposte Stance and Focus Attack unchanged. Canonical magnitudes: [global design rules](../../Shared/global-design-rules.json). Actual gameplay verification remains pending.

### Decision 287 — Warrior level-15 talent migration (owner-delegated)
Retain Boost HP (211) alongside Accuracy (256) and Vicious Stance (312); remove Fast HP Recovery (212) only as a selectable talent. Preserve both natural contributions and rank eligibility. The +100% natural flat HP specialization (169) supports a distinct durability build: +150 HP Duelist / +480 Dreadnought at MOBA 40; the old recovery talent's maximum increment is only +4 HP per 3s. No new HP scaling.

### Decision 288 — Gladiator level-25 talent migration (owner-delegated)
Replace Vicious Stance (312), now offered at level 15, with Final Frenzy (290). Retain Sonic Move (451) and Lionheart (287). Reuse the approved 266 low-HP specialization: add 100% of the natural conditional flat P.Atk contribution at actual HP and rank, never multiply whole P.Atk; preserve existing low-HP curve and threshold. Different from the other mobility/control-resistance choices. Gladiator tier 25 is an explicit lineage placement; Dreadnought tier 35 remains unchanged. Curve and gameplay balance pending.

### Decision 289 — Treasure Hunter level-25 talent migration (owner-delegated)
Replace Vicious Stance with Critical Chance (137), reusing decision 176's +100% natural base-relative critical-rate contribution (not whole crit chance, no Blow/critical damage increase). Retain Esprit (171) for running sustain and Focus Chance (356) for positional Blow success. A sustained physical-basic-attack alternative to positional burst or sustain. Natural Critical Chance and all other natural ranks remain intact.

### Decision 290 — Hawkeye level-25 talent migration (owner-delegated)
Replace Vicious Stance with the same canonical level-25 Critical Chance (137) specialization as Treasure Hunter; retain Snipe (313) and Hawk Eye (131). Its sustained basic-attack crit-rate bonus is an alternative to timed offensive buffs; same-tier choices cannot stack with each other. Preserve rank and bow gating, and no added range (267/273). No new activation.

### Decision 291 — Critical-damage effect-family collision (owner-delegated)
Vicious Stance (312) and Critical Power (193) both add flat cAtkAdd in the pinned source and in the approved basic-attack critical specialization. Under 234, the new shared level-15 pair cannot be followed by a second selectable critical-damage specialization. Replace selected Critical Power at level 25 in Abyss Walker (36) and Phantom Ranger (37) with Esprit (171): +100% of natural flat HP/MP running recovery contribution under 195; same running predicate, rank eligibility, no new action, no whole-resource multiplier. Keep the dagger/bow mastery and Light Armor Mastery alternatives; preserve natural Critical Power and Long Shot. Supersede only the selectable Critical Power grants 211/268. No change to natural skills, other talent tiers, controls or source data. Tier-25 Esprit uses the existing shared effect, including Treasure Hunter; retain prior Sagittarius tier-35 offer. Six requested tier migrations and two discovered effect-family migrations are complete in reviewed Human/Dark Fighter design. Elf/Orc remain source eligibility only; gameplay tuning, playable generator and Unity integration pending.

### Decision 295 — English progression wiki

The wiki uses three separate progression views (Skills & talents, Equipment, Tattoos) for the same reviewed hierarchy and class detail route. Projected source ranks are optional and off by default. English is mandatory for repository-authored documentation, data and UI. Do not promote source projections to playable acquisitions. No design magnitude or Unity changes.

### Decision 296 — Elf martial design and wiki
The [Elf class overlay](../../Shared/elven-fighter-design.json) extends the reviewed Dark Fighter kits and is consumed by the wiki build. Start future Elf balance passes with the [Elven Fighter design](../design/elven-fighter.md) and [backlog](../balance/backlog.md). Decision 297 audits kit coverage, preserves the two original sustain skills and applies the same song and dance casting rules. Keep Elf Symbols source-only and verify match-level unlock mapping before gameplay export.

### Decision 298 — Human archer corrections and Symbol exclusion
Use the [shared archer overlay](../../Shared/archer-design.json) for Hawkeye and Sagittarius. The wiki resolves these bindings over the legacy roster, with Lethal Shot as Sagittarius R. Apply the global no-Symbol rule to future class reviews and gameplay export.

### Decision 299 — Shared Archer shot progression (owner correction)
All Archer branches evolve Power Shot (56) into Double Shot (19) on Q. Stunning Shot (101) is W tap; Lethal Shot (343) is W hold, third class only, with independent cooldowns. Hamstring Shot (354) is Hold E at third class. Remove Burst Shot (24) globally from playable kits and Freezing Strike (105) from Phantom Ranger and Ghost Sentinel only. Preserve Fatal Counter (314) on Hold Q and its approved mastery, and Evade Shot (369) on R for eligible third classes. Preserve original source records, effects and talents. Sagittarius resource skills must respect original acquisition eligibility; verification remains pending. Wiki overlay and regression assertions updated; execution validation pending. No Unity changes.


## Decision 300 checkpoint — Sagittarius resources
Owner approved option B (uptime-adjusted passive conversion). Shared/archer-design.json commit 7cd2c3e2991a455d61e6becfbff4327405b2a852 records verified source values and removes canonical Human auxiliary 4 binding. Soul 303 and Spirit 415 become natural passives with full original magnitudes, zero activation cost, original rank eligibility across all three Archer branches. Pain 417 and Rapid Fire 413 remain active; Blessing 416 conversion not approved. Source recovered: Hl4p3x/L2JServer_C6_Interlude at f3d3b329657c0f031dab107e6d4ceb5ddad0bea6, dist/game/data/stats/skills/{0300-0399,0400-0499}.xml; acquisition dist/db_installer/sql/install/skill_trees.sql. Next: extract complete skill XML catalog with provenance and all ranks, reconcile acquisition and class records, global passive policy, wiki generator, history and balance backlog; run all design tests and wiki build. Current checkpoint is partial, no tests run. Do not claim full extraction or migration complete. Use GitHub connector for commits; CoreWerk read-only source consultation authorized.


## Decision 300 continuation — pinned source extraction and canonical Archer design
The pinned C6 source at `Hl4p3x/L2JServer_C6_Interlude@f3d3b329657c0f031dab107e6d4ceb5ddad0bea6` has a complete source-only extraction of 34 skill XML files (2,684 extracted `<skill>` elements) in `Reference/interlude-c6/`, committed in `ccee8a4253ab9582eed96068a9a31b084e5d145d`. Every extracted skill retains original XML (and thus effects/enchant data), explicit rank tables and source location. Source-only reference must not be mistaken for playable skills. Acquisition remains separated in `Shared/source-acquisitions.json` and was **not regenerated** by extraction.

Approved Decision 300 is canonical in `Shared/archer-design.json` and `Shared/global-design-rules.json`: passive 303 and 415 at full original ranks across the six Archer descendants; remove their buttons in wiki resolution, retain active 417 and 413, and leave 416 unconverted. `Shared/self-buff-policy.json` retains the historical 415 fallback audit entry for coverage checks, explicitly annotated as superseded for playable design; no duplicate fallback grant. Historical `HumanFighter/` and `DarkFighter/` class rows are not the approved runtime implementation. Subsequent continuation should inspect GitHub Actions Design Wiki CI for full tests/build and record actual status, then review 416 independently. Do not reapprove 300, do not run Unity generators, and do not add unapproved skills or tune new magnitudes.


## Decision 301 — owner rationale, approved
Blessing of Sagittarius (416) was approved for **natural passive** conversion using the same sustained-uptime criterion as decision 300, not a speculative MOBA nerf. Original 1,200-second duration versus 6-second reuse allows uninterrupted manual upkeep; retain original 10%/20%/30% physical skill reuse reduction, remove button and MP activation costs, preserve acquisition at 58/66/74 only in Hawkeye/Silver Ranger and inherited third jobs (9/24/92/102). Phantom Ranger/Ghost Sentinel (37/109) do not acquire 416 and must not receive it. The canonical design is in `Shared/archer-design.json`; `Shared/self-buff-policy.json` keeps the legacy fallback audit entry tagged as superseded for playable design. Wiki generator and regression check source ancestry; keep Pain 417 and Rapid Fire 413 active. Source rank milestones and balance still require independent gameplay validation. Original icon 416 unavailable; display text until owned asset is found. Do not reopen decisions 300 or 301 without explicit request.


## Post-301 Archer uptime source audit
Source audit in [Archer buff uptime](../design/archer-buff-uptime-audit.md): Rapid Fire 413 and Dead Eye 414 each last 120s with 180s reuse (theoretical maximum uptime 66.7%), therefore are **not** passive-equivalent to Spirit 415 and Blessing 416. Their ranged offensive trade-offs and fixed downtime support preserving existing active designs, with no new gameplay decision or balancing change. Pain 417 is an instant HP-to-MP transaction, likewise not an upkeep buff. Next: review remaining short-duration skills and class-specific input constraints. This is a source-backed audit, not new approved skill grants.


### Archer follow-up audit (no new approval)
Rapid Shot 99 is already a reduced approved fallback passive (decision 292), so its 1200s/10s source evidence does not reopen its magnitude. Hawk Eye 131 is 300s/10s but trades 10% P.Def for +6/+8/+10 Accuracy: permanent conversion would remove tactical opt-out. Keep current selected active design until explicit review. Detailed comparisons: `docs/design/archer-buff-uptime-audit.md`.


## Decision 302 — Hawk Eye converted to selected passive
Owner directly approved Hawk Eye 131 conversion; preserve level-25 Hawkeye talent selection, original rank Accuracy +6/+8/+10 and P.Def penalty ×0.90, remove legacy auxiliary 3 recast. Original C6 duration 300s and reuse 10s: sustainable permanent upkeep already. Do not grant 131 unconditionally to Sagittarius or other Archer branches: it is selected only with the relevant talent choice. Canonical `Shared/archer-design.json#shared.hawkEyeDecision302`. Rapid Shot 99 remains previously approved 4%/6% bow attack speed fallback; original source was 8%/12%, lasting 1200s/reuse 10s, and is not reopened. Verification by GitHub Actions required. No Unity changes.


## Decision 303 — Correction to delegated #292 assumptions
Decision 303 owner correction: Rapid Shot (99) retains original +8%/+12% bow attack speed and stacks with Haste (1086). Previous 4%/6% and Haste suppression were delegated #292 assumptions, not individually owner approved. Confirmed exact nonstack pairs: Attack Aura (77)/Might (1068), Defense Aura (91)/Shield (1040). Do not infer nonstack from sharing a stat. Other delegated #292 reductions and suppression pairs require provenance review, and are not ratified here. No Unity runtime changes. Canonical: `Shared/self-buff-policy.json#rules.suppressionPairPolicy`, `Shared/rogue-design.json#approvedRapidShot`. The design resolver now requires exact active provider skill ID for suppression; a family ID alone cannot override original stacking. Verify GitHub Actions after commit.


## Post-303 audit — restoration of earlier explicit owner approvals (not a new owner decision)

Delegated decision #292 was applied too broadly; these changes restore earlier individually approved owner designs and source values without requiring a new balance approval. War Cry (78) is a 60-second/180-second active +20/+25% P.Atk power window, on Warrior/Gladiator E per owner decision 24; Gladiator's selected Lionheart (287) is triggered by War Cry, not a second E action. The Duelist's separate Master of Combat adaptation (owner decision 14) remains authoritative; Warlord/Dreadnought Battle Roar remains unchanged. Reflect Damage (86) is a selected active buff on Dark Avenger/Hell Knight auxiliary 1 per decision 190: original 10/15/20% eligible melee-basic reflection, 60s duration, 90s cooldown, source activation MP preserved, not a permanent fallback. Attack Aura (77) and Defense Aura (91) restore original +8/+12% stat multipliers under owner decisions 202/203; passive input simplification retains the two owner-confirmed nonstack interactions with Might (1068) and Shield (1040) respectively. Rapid Shot (99) retains original +8/+12% and stacks with Haste under #303. All other #292 source-only or individually unconfirmed fallbacks remain unresolved; their numeric effects were not changed here. Pinned source: `Reference/interlude-c6/skills/0000-0099.json`. This concerns design records/wiki, not Unity runtime.

Run design tests, shared reconciliation, wiki generation and UI tests from the current main. Avoid undoing owner decisions 14, 24, 190, 202, 203 and 303 when doing further fallback-family work.


## Decision 232 global exclusion validation
The shared resolver reads the Wisdom (328) and Health (329) natural-only exclusion from `Shared/global-design-rules.json` and fails if either appears in any resolved class's selectable `talents`. Their natural passive acquisition remains intact. The six Human Fighter third-job trees each resolve to three selectable talents, with approved replacements represented in their class records; Duelist and Dreadnought summaries no longer claim those replacements are pending. Validation passed locally: 157 Python tests, context and approval clause freshness, registry and fighter reconciliation/review checks, wiki generation, and UI regressions. This remains design-only; numeric gameplay validation and Unity integration remain separate pending work.

The #232 authority now also resolves as a class-wide `selectionConstraints` record, linked from each class query to `Shared/approval-clauses/global-rules.json`; its provenance is no longer reported as unprojected. The same global clause file projects decision #234's registered effect-family uniqueness rule, the Power Break owner correction associated with #278, global Symbol exclusion under #298, and armor eligibility #294. The resolver rejects repeated numeric talent identities anywhere in a playable class ancestry, rejects any ancestry that offers more than one member of a registered effect family, fails if Power Break (115) or any excluded Symbol (454–460) appears in an active slot, and carries the global no-talent-range rule (#267), delegated Elf progression (#296), Elf song groups under #297, Snipe’s selected no-extra-range effect (#273), and the shared stop-before-unaffordable-segment rule (#304). Source-natural ranks remain outside this talent-offer check. The non-wiki class query accepts optional selected talent IDs, validates them against the class ancestry, and only then emits build-conditioned effects: Judgment's approved Shield Stun composite (#194), Esprit's regeneration specialization (#195/#291), and Snipe/Archery no-extra-range effects (#267/#273). With no selected build supplied, it marks selection state as `not_supplied` and adds no conditional effect. The clause index now validates 51 clauses and 57 targets, including explicit active-slot projections from decisions 14, 15, 24, 26, 34, 182, 187, 218, 226–227, 240, 242, 244–246, 252, 277, 293 and 298. Each class query reports migrated and unmapped field pointers without inferring authority for unmapped fields. The generated coverage map lists 1,935 mapped and 218 unmapped pointers across 89 classes (90.0% projection coverage: 77 natural passive fields, 94 active slots and 61 talent fields remain unmapped). Approval clause files are checked against the versioned JSON Schema in `Shared/approval-clauses/schema.json` by both pull-request and Pages CI. Stage 2 resolver extraction now meets its acceptance criterion for current records: shared wiki/query output with all-89-class parity. Legacy-input normalization and wider approval coverage are Stage 3 work.

The new `tools/design/talent_family_audit.py` inventories all 10 canonical specialization records with offers or historical offers. It reports three same-stat P.Atk candidate pairs among source IDs 144/209/217; none overlap within a playable class ancestry. They remain unclassified because equal P.Atk contribution alone does not prove a shared effect family. Decision #234 currently registers only the exact 193/312 basic critical-damage family; #291 retired the 193 talent offers on Assassin descendants.


## Post-303 provenance pass and wiki auto-deploy
The Design Wiki workflow (`.github/workflows/pages.yml`) already triggers on `push` to `main`, runs Python + JS tests/build, then deploys to Pages. No manual workflow dispatch needed. Last verified prior run `50699238154` succeeded on commit `4f1c187f5dcffb8de3c3b28f731a1043d863d32b` including deployment. Updated source-level self-buff provenance audit: `docs/design/self-buff-approval-audit.md`. Do **not** infer provider suppression from a common attribute or same family: the reference resolver emits distinct effects by source ID. Source-only #292 reduction candidates remain unapproved/ungranted; later #300/#301 passives 415/416 now report full original magnitudes while historical draft values are kept separately. Independently approved numerical nerfs for 197/256/312 are preserved. Inspect actual GitHub Actions run after push, and do not manually trigger the wiki workflow.

### Decision 306 — Rivalry

The [rivalry opening](../design/principles.md#rivalry-opening) is recorded in `Shared/global-design-rules.json` under `rules.rivalryOpening`. See [the balance backlog](../balance/backlog.md) for the travel-time check.

### Decision 307 — Protected bases

See [team sanctuaries](../design/principles.md#team-sanctuaries) and `rules.baseSanctuary` in `Shared/global-design-rules.json`. Preserve decisions 77, 110, 120 and 306. The March prototype mirrors the spawn, Core, gates, outposts and lanes on a shared layout. Structure combat beyond the Core and level-based respawn timing still need balance work.

See [lane defenses](../design/principles.md#lane-defenses-on-black-lions-march) and the prototype values under `rules.baseSanctuary.blackLionsMarch.laneDefenses`. Defenders see translucent physical gates and attackers see solid panels. Reserve the energy field for spawn protection. Use the Fort and Keep durability ratios for outposts and cities respectively. The 20 to 1 HP conversion is provisional. Preserve independent destruction of gates and towers. Review mirrored breach timing and camp access before treating any tuning as settled.

See [lane waves](../design/principles.md#lane-waves-on-black-lions-march) and `rules.baseSanctuary.blackLionsMarch.laneWaves`. The level-one prototype displays shared lane XP. Test the provisional guard priority on towers and compare assisted breaches with solo runs before tuning durability. Other XP sources and the progression curve still need integration.

The March guard timing playtest uses the client animation markers and arrow flight under [decision 307](../design/principles.md#lane-waves-on-black-lions-march). See `rules.baseSanctuary.blackLionsMarch.laneWaves.attackTiming` and the siege checks in the balance backlog. This has no effect on hero loadouts or attack speeds.

March now stages the opening [guard columns](../design/principles.md#lane-waves-on-black-lions-march) before hero control. See `rules.baseSanctuary.blackLionsMarch.laneWaves` for timing. Watch side-lane heroes take direct routes while guards stay on their roads.

March uses the owner-approved hybrid rule for lane XP. See the lane wave record for proximity, recovery time and pickup distance. Ensure the original death and its globe can only credit the eligible team once. The rule leaves decision 107 on regeneration intact.

### Joint Elf review checkpoint (308–318)

Starter and Temple Knight/Eva complete for qualitative review. Sprint and Spirit Barrier use original magnitudes; Vengeance and Fortitude restored across all four third-job tanks; Elf Deflect Arrow corrected and Eva talent replaced with Touch of Life Mastery. Next joint review: Swordsinger/Sword Muse, then Scout branches; compare full source acquisition against resolved output. Do not advance to Orc or infer new approvals.


## Elf Fighter joint review closure — decisions 319–335

- **319: Elven song groups.** Five learned-only sequences: 1 Fighter (Wind, Hunter, Champion); tap 2 Sustain (Life, Vitality); hold 2 Physical Defense (Earth, Water, Vengeance); 3 Mage (Warding, Renewal, Meditation); 4 Elemental (Invocation, Flame Guard, Storm Guard). Follow the same segmented cast and MP rules as dances, independent tap/hold cooldowns. Vengeance retains original 20% melee basic attack reflect for 120 seconds.
- **320: Psycho Symphony evolution.** At level 30 Psycho Symphony replaces Sword Symphony on E with one cast combining the physical area damage of Sword Symphony and the movement, attack and cast speed debuffs of Psycho Symphony. Preserve source effect identities; composite power, MP, timing and rank mapping remain pending balance. Silence remains R.
- **321: Exclude Holy Blade.** Holy Blade is situational undead utility and excluded from Singer/Muse; retain original source evidence.
- **322: Swordsinger level 25 talents.** Offer Sword/Blunt Mastery (+100% of natural flat P.Atk), Martial Discipline (personal P.Def/M.Def), Arcane Ritual (personal max MP/MP regeneration). Custom stat magnitudes remain pending. Retire Symphonic Reach; do not repeat Sword/Blunt Mastery at 35.
- **323: Sword Muse level 35 talents.** Inner Rhythm natural 10% song/dance MP reduction, selected total 20%; personal Blade Discipline +10% sword/blunt attack speed (separate from dual-sword BD variant); Silent Verse 25% less Song of Silence reuse alone, all other components unchanged.
- **324: Exclude Charm from Scout line.** Exclude Charm as situational PvE utility throughout the Elf Scout branch, completing the Elf review.
- **325: Restore Acrobatic Move.** Restore the source-eligible natural running evasion +4/+5/+6 while voluntary movement at a run occurs. Keep selected +100% specialization where already offered. No new talent or standing-still evasion.
- **326: Elven Scout level 15 talents.** Retain the shared Rogue/Assassin offers: Accuracy +2, Vicious Stance 60% source flat basic critical damage, Quick Step +100% of source flat movement speed contribution.
- **327: Mortal Strike and Focus Death.** Mortal Strike is active dagger-only auxiliary 4 in Plains Walker and Abyss Walker; replaced by Focus Death at third class, not a concurrent buff. Preserve source rank eligibility and original timing. Mortal Strike rank rates unresolved because the base source chance table is ambiguous; no guessed values. Focus Death keeps original blowRate 1.6, critical rate 0.7, front critical damage 0.7, rear 1.9, 120s duration/reuse.
- **328: Bleed continuity across daggers.** Retain dagger-only Bleed on Hold Q in all three first-profession dagger/bow classes and their dagger descendants; Q remains Mortal/Deadly/Lethal Blow. No archer carryover. Source seven ticks every three seconds, original rank-dependent damage and CON resistance; no invented slow.
- **329: Plains Walker Entangle.** W tap Backstab, hold W Entangle; retain original acquired Entangle slow and independent reuse.
- **330: Exclude MMO-only Elf dagger utility.** Exclude Unlock, Lure, Fake Death, Silent Move, Rest of Chameleon and Summon Treasure Key where source eligible; no additional PvP concealment or effect.
- **331: Plains Walker level 25 talents.** Retain Dagger Mastery (+100% natural flat P.Atk), Esprit (+100% running HP/MP recovery contribution), and shared Light Armor Mastery specialization.
- **332: Third dagger focus pairs.** Wind Rider tap 4 Focus Death, hold 4 Focus Chance; Ghost Hunter tap 4 Focus Death, hold 4 Focus Power. Adventurer preserves its previously selected Focus Chance on 3 and receives Focus Power on 4. All focus buffs mutually exclusive using original focus stack group; exact positional source modifiers, dagger gate, independent reuse.
- **333: Remove Focus Skill Mastery toggle.** Exclude Focus Skill Mastery toggle (334); preserve natural Skill Mastery (330) and its selected +100% specialization. Restore omitted natural Skill Mastery and previously approved natural-only Wisdom wherever source eligible; do not change prior Human choices.
- **334: Wind Rider Dodge and level 35 talents.** Dodge on R: original five-second melee physical skill-evasion window, not universal invulnerability. Keep original 600-second reuse as source reference pending MOBA balance. Skill Mastery, Assassination (blow success only) and Acrobatic Move (running evasion) each grant +100% of natural contribution when selected.
- **335: Silver Ranger and Moonlight Sentinel closure.** Delegated final review: source-eligible original Rapid Fire remains an active bow stance on Hold D (120s/180s, +62–100 P.Atk by rank, +20% attack speed, -300 bow range); Rapid Shot natural +8/+12% remains effective, because neither source declares a common stackType and no nonstack exception was approved. No new nerf. Moonlight Sentinel R Evade Shot: bow hit power 2020, +6 Evasion for 30s, source 300s cooldown; retain source values pending MOBA balance. Keep Q Double Shot, W Stunning Shot, third Hold W Lethal Shot, E Entangle, third Hold E Hamstring, D Elemental Heal, shared resource passives; Burst Shot excluded under 299 and inventory quivers excluded. Level 25 Bow Mastery, Esprit, Light Armor Mastery; level 35 Skill Mastery, Archery (natural range preserved, no selected range amplification), Acrobatic Move. No new slot or tuning.

Design-only. Source and synthetic contract checks are not gameplay balance or Unity implementation evidence.
