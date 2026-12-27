# Interlude of the Storm

**Current override #294:** Only Gladiator/Duelist can choose Light or Heavy. Former dual-permission classes are Light-only; existing Heavy-only tanks remain Heavy-only. See Shared/global-design-rules.json#rules.armorEligibility for the canonical current rule, including Dreadnought talent eligibility. Historical gear rows remain source evidence.
MOBA inspired by Heroes of the Storm, using Lineage II Interlude class identity, combat and equipment. Target match 30–45 minutes. Working scale 40 levels, independent of match duration; tune XP curve later. Class changes at 10, 20, 30; talents at 5, 15 (Human Fighter choices approved), 25, 35 (Human Fighter choices approved). Equipment grades are NG at 1, D at 10, C at 20, B at 30, A at 35, S at 40.
Three customization pillars: skills/class (what you do), talents (how), equipment (attributes and tradeoffs). Automatic passives are class identity; selectable talents are mutually exclusive per milestone and persist. Prefer original skills and icons, adapt active/toggle skills into conditional or permanent passives where appropriate. Preserve weapon requirements and muscle memory. Four core active slots plus R at third class; contextual slots can consolidate related skills. Empty slots are acceptable when weapon mechanics compensate. Third class can evolve existing slots as well as add ultimate.
No shop, gold economy, crafting or inventory juggling during match. One weapon configuration and one armor set per grade; shield when compatible. Commit until next grade. Early equipment choices do not lock future class. At class/grade milestone, replace equipment and incompatible skills together. At second job, narrow weapon families to iconic class weapon; armor remains a meaningful choice. Masteries apply automatically only when equipment matches. One representative top weapon per family in early grades; more alternatives only for meaningful differences. Whole armor sets, not individual pieces. NG Wooden and Bronze only. Original item values and formulas are baseline, MOBA overrides separate.
Templates can preselect class, gear and talents; apply at milestones, allow edits before milestone. Manual decisions otherwise; exact safe interaction UX pending. Communicate class evolution with icons, animation, skill replacement preview. Archer has thin personal always-visible basic attack range circle, updates immediately with gear/buffs/debuffs/talents; skill ranges separate on targeting. Each team independently shares one XP pool and one level under decisions 74–75.

Third-job closure method (owner-approved): review third-job additions as a whole, select the strongest role-defining actions, upgrade matching slots or consolidate variants with explicit input/shared cooldown when scarce. Retain earlier talent choices and their functional triggers when slots evolve. After active kit closes, use genuine passive skills (including inherited passives where necessary) for level-35 choices rather than converting unused actives just to fill talent slots. Existing approved conversions, including War Cry absorption, remain exceptions. Distinguish direct owner approval from explicitly delegated final design. Use original game expression and assets; source names/trees are comparative research, not a mandate to reproduce proprietary assets or the existing game.

Passive inheritance (owner approved): Automatic passives of the same name evolve in rank without duplicate stacking; generic masteries are replaced by specialized masteries, and incompatible equipment masteries have no effect. Selected talent bonuses are independent permanent ranks. Relax persists throughout the tree.

Owner directive: Interlude mechanics are the default; adapt only for a demonstrated MOBA need. Polearm multi-target basic attacks must not receive an artificial secondary-target damage penalty: lower MOBA enemy density already reduces aggregate AoE output. Preserve original weapon/mastery behavior as baseline; verify geometry, target capacity and per-target combat formulas before implementation. Exact retail damage distribution remains unverified. References: https://l2interlude.com/en/skill/polearm-multi-attack/ ; https://linedia.com.ua/en/wiki/Polearm_Mastery_%28216%29 .

Target Lockout is an approved global MOBA combat mechanic for target-removal skills (Trick, Bluff, Mirage, Shock Blast, Earthquake, Shield Slam). Clear affected target and temporarily prevent manual/automatic reacquisition of designated targets; movement, untargeted skills and other eligible targets remain available. Shared implementation; skill-specific scope and durations deferred. Not a stun or invulnerability.

Target Lockout execution semantics: interrupt automatic basic attacks and cancel in-preparation skills requiring the lost target. Already launched projectiles, untargeted area skills in preparation and applied periodic effects continue normally. Movement and other eligible targets remain available. Skill-specific additional interrupts (e.g. Shield Slam) remain independent.

Target Lockout scope: for Trick, Bluff, Mirage, Shield Slam, Shock Blast and Earthquake, each affected enemy is temporarily prevented from targeting only the character originating the effect. Other eligible targets remain available, including for area skills. Other skill effects remain independent.

Hate/Vengeance forced targeting overrides Target Lockout against the provoking tank during the taunt only. Lockout timer continues normally; any remaining lockout resumes restricting selection when taunt ends.

Lethal Strike: restore original Interlude probabilistic Half/Full Lethal as global mechanics, superseding low-HP bonus damage adaptations for Lethal Blow and Lethal Shot. No target HP threshold. Baseline PvP Half Lethal reduces CP to 1, Full Lethal reduces HP and CP to 1; PvE Half Lethal removes half current HP, Full Lethal may kill. Preserve original boss restrictions and skill-specific eligibility. Exact retail effects, proc rates, damage ordering and skill-specific availability require verification; numerical tuning and CP system pending.

Owner directive: no Combat Points (CP) system in the MOBA. PvP harassment is intentional core gameplay; no extra PvP-only protective resource. This resolves the prior CP dependency and supersedes all CP implementation proposals. CP-dependent effects of Half Lethal, Touch of Death and Master of Combat require explicit review; do not automatically convert CP effects to HP. Full Lethal HP behavior remains baseline pending verification.

Half Lethal: owner-approved CP-free MOBA adaptation removes half of the target's current HP on successful proc in both PvP and PvE. Supersedes PvP CP-only effect; preserve boss restrictions. Proc rates and damage ordering deferred. Other CP-dependent effects reviewed individually.

Full Lethal: approved CP-free mechanic sets PvP target HP to 1 and instantly kills eligible PvE monsters on successful probabilistic proc, regardless of current HP. Bosses immune to lethal effect. Skill eligibility, damage ordering and proc rates remain pending verification/tuning.

Armor set selection uses original chest icon; automatically equip matching chest, legs, gloves and boots, using same-grade generic equivalents where dedicated pieces are absent. Full-body pieces cover chest and legs.

Helmets are entirely excluded: no slot, visual asset, individual stats or set completion requirement. Apply original set bonuses without helmets.

Shield remains part of weapon configuration; original shield-specific additional armor set bonuses activate only with the corresponding shield, independently of base set bonuses.

All six grades use the [shared approved catalog](../../fighter-gear.tsv) under decision 114.

Approved No Grade catalog: Falchion (one-handed sword), Flanged Mace (one-handed blunt), Zweihander (two-handed sword), Great Spear (polearm), Shining Knife (dagger), Composite Bow (bow), Bone Shield, Wooden light armor and Bronze heavy armor. Shield optional with compatible one-handed sword/blunt. Exact retail item names, IDs, stats, generic gloves/boots and assets require validation; no numerical tuning approved.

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


117. Owner approved delayed class transfer resource behavior: team level and natural HP/MP growth continue while the current class remains active. On transfer recalculate maxima for the selected class at current effective level and preserve current HP/MP percentages, without bonus healing, shot refill or cooldown reset. Implementation proposal (not separately owner-approved): extend the current normalized segment beyond its next growth anchor using its terminal derivative, rather than extrapolating quadratic acceleration; verify against all legal delayed-transfer routes before adoption. Shared ancestry segments have identical next base anchors in the current Fighter dataset. Decision 116 on-time tables remain unchanged. HP/MP growth design baseline complete for both Fighter races; independent coefficient corroboration and Unity implementation/tests remain outstanding. Regeneration and skill/equipment modifiers are separate balance work.


118. Owner approved movement-independent natural HP/MP regeneration. Remove sitting, standing and running regeneration multipliers; combat movement does not alter natural regeneration. Preserve CON/MEN influence and level scaling. Relax remains a passive regeneration modifier without sitting. Source C6 Formulas.java calcHpRegen/calcMpRegen and getRegeneratePeriod: original movement factors 1.5 sitting, 1.1 stationary, 1 walking, .7 running; original tick 3 seconds. MOBA tick cadence, base rates, level modifier and base-zone acceleration remain to be validated/decided. Source: https://github.com/Hl4p3x/L2JServer_C6_Interlude/blob/f3d3b329657c0f031dab107e6d4ceb5ddad0bea6/java/org/l2jserver/gameserver/model/skills/Formulas.java


119. Owner approved continuous HP/MP regeneration: convert the original three-second tick amount into a per-second rate by dividing by three; integrate rate over simulation elapsed time, clamp to resource maxima, and retain fractional precision. No movement modifiers (decision 118). Base rates, level modifier and base-zone acceleration still require validation.


120. Owner approved full HP/MP recovery in base within ten seconds. Implementation interpretation: continuous recovery of 10% of each maximum resource per second simultaneously, replacing natural regeneration while inside the designated recovery zone, clamped to maxima. No racial or class penalty. Full resources on respawn remain unchanged. Base recovery is a MOBA adaptation, not an Interlude source value. Natural regeneration baseline remains as in fighter-regeneration.csv; passive modifiers and Unity integration/testing remain pending.


121. Owner approved preserving Esprit's original running condition as a skill-specific exception to movement-independent natural regeneration. Applies in and out of combat; stopping removes only Esprit's additive bonus. C6 skill 171 ranks HP/tick 2.5,3,3.5,4,4.5,5,5.5,6; MP/tick .8,.9,1,1.1,1.2,1.3,1.4,1.5. Divide by three for continuous rates. Other verified C6 additive modifiers: Relax 226 +5 HP/tick (adapted out-of-combat passive, no sitting); Fast HP Recovery 212 HP/tick 1.1,1.6,1.7,2.1,2.6,2.7,3.4,4; Focus Mind 191 MP/tick 1.1,1.5,1.9,2.3,2.7,3.1. Source pinned f3d3b329657c0f031dab107e6d4ceb5ddad0bea6, dist/game/data/stats/skills/0100-0199.xml and 0200-0299.xml. Rank acquisition and MOBA talent rank mapping remain pending; no Unity tests performed.


123. Owner approved original C6 player derived-stat multipliers using fractional C2 effective level L: F=(89+L)/100; P.Atk STRbonus*F, M.Atk INTbonus^2*F^2, P.Def F, M.Def MENbonus*F. Preserve original operation ordering; equipment replacement offsets and mastery ordering still require validation. Sources: Hl4p3x/L2JServer_C6_Interlude f3d3b329657c0f031dab107e6d4ceb5ddad0bea6 Formulas.java and oonym/l2InterludeServer 4a89de6427a4148308aaedc24f87c5db93b35f40 Formulas.java. Both L2J lineage, not independent retail proof. No Unity tests performed.


124. Owner clarified equipment is not an inventory or individually manipulable items. Armor sets are indivisible progression selections with consolidated full-set stats, including original helmet contribution where applicable, without a separate helmet slot or visual requirement. Preserve original aggregate set bonuses. Shield remains a separate equipment contribution and conditional set-bonus input; do not conflate shield defense with ordinary P.Def. Source slot offsets are reference-only and should be folded into aggregate set values rather than runtime inventory logic. Jewelry representation remains unresolved. Numerical set audit and Unity implementation/tests pending.


125. Owner approved incorporating the aggregate M.Def of a grade-matched jewelry set into each Armor Set automatically. No independent jewelry selection, inventory or runtime jewelry slots. Same-grade armor sets share the jewelry M.Def baseline, with original set-specific modifiers applied separately. All five original jewelry slots are represented by the aggregate, replacing the raw 41 M.Def baseline; apply MEN bonus and C2 level factor according to decision 123. Exact jewelry families, source IDs and aggregate values per grade remain to be verified; previous illustrative family list is not approved source data. Unity implementation/tests pending.


126. Owner approved automatic mastery rank progression using C2 effective level mapping. Preserve source skill IDs, class acquisition and inheritance, weapon/armor conditions and highest eligible rank per ID (never stack previous ranks of the same ID). Respect actual acquired class and approved talent gates; no skill points or manual training. Source XML confirms generic Weapon Mastery 141 multiplier 1.085 at 0x30 and flat ranks 2/3/4 at 0x40; specialized weapon masteries and armor mastery flat bonuses and Magic Resistance 147 at 0x40. Preserve distinct same-name skill IDs and original operation priorities. Full 27-template skill-tree acquisition audit, cross-ID inheritance verification, equipment aggregates and 40-level numerical validation remain pending; Unity implementation/tests not performed.


127. Owner clarified every Armor Set must represent all five original armor slots (chest, legs, head, gloves, feet), regardless of original set-bonus membership. Fill missing slots with equivalent-grade and equivalent equipment-tier original pieces, preserving source set bonus requirements separately. Full-body armor covers chest and legs once. Aggregate P.Def includes all five slots, including helmet without a runtime slot or visual requirement; fighter residual innate P.Def is 4 before level scaling. Shield remains separate. Exact complementary item IDs and values require source audit; no invented set bonuses. Apply to all grades and both fighter rosters.


128. Owner approved Bronze Set (NG Heavy, chest ID 26) granting +5% P.Def as an original Interlude of the Storm adaptation, not a retail Interlude set bonus. Apply a separate 1.05 P.Def multiplier while the Bronze Set is equipped, independent of shield selection. Preserve complete armor slot aggregate under decision 127. Exact operation priority relative to other modifiers and Unity implementation/tests remain pending.


### Owner clarification — complete armor set invariant
Reinforces decisions 124 and 127: every armor set is granted complete and indivisible, with all five original armor slot contributions (full-body armor counted once) and every ordinary set bonus automatically active. Individual chest, legs, head, gloves and boots requirements are source provenance only, never runtime activation conditions. The only equipment-dependent variation within an armor set is the shield, according to class eligibility and actual equipped shield; preserve original matching-shield conditional bonuses. This does not waive intrinsic weapon-specific effect predicates (e.g. Majestic archery) or grant enchant bonuses automatically. Composite adaptation remains pending.


### Owner decision — breath capacity
Remove breath capacity bonuses entirely, without replacement or compensation. Applies to Doom Heavy (3525) and Doom Light (3527), preserving all other effects. Retain original XML as provenance. Weight capacity and Composite replacement remain separate pending decisions.


### Decision 129 — approved weight and breath adaptation
Remove all weightPenalty and breath effects without compensation, except Composite (3512), whose sole ordinary bonus is replaced with +5% Max HP (multiplier 1.05). Preserve Composite matching shield skill 3546 (M.Def multiplier 1.0526). Preserve all other original effects. Affected weight skills: 3512,3521,3531,3539,3555; breath skills 3525,3527. Bronze decision 128 remains +5% P.Def. Raw source XML remains unchanged. Composite multiplier operation priority to be verified during numerical integration; Unity implementation/tests pending.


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


### Decision 150 — impactful passive specialization (owner approved)
Each selected passive specialization adds 100% of the natural passive contribution, not 100% of the entire character stat. Supersedes adjacent-rank delta and half-strength single-rank proposals. Additive operations double their contribution with one matching talent; multiplicative operations double deviation from unity (1.1 -> 1.2, .8 -> .6, 2 -> 3). Multiple matching selections contribute independently; natural ranks remain highest eligible source rank, with original predicates. Early starter talents use first source rank before natural acquisition as existing proposal, then track natural rank where available; exact cross-class rank mapping remains pending. Wisdom/Health 20% -> 40% resistance; Skill Mastery stat +2 -> +4. Discrete mechanics (including polearm target count), probability caps and other incompatibilities require separate evaluation. No new slots, no free MP-consuming toggle conversions. Unity and generated tables not yet validated.


### Decision 152 — shared auxiliary skill controls
Owner directs auxiliary 1/2/3/4 controls for generic cross-class skills, not every toggle or every MP-consuming skill. Class-defining mechanics remain Q/W/E/D/R (including Riposte Stance, Focus Attack, Thrill Fight). Stable global bindings: Accuracy 1, Vicious Stance 2, only available when selected and eligible; empty slots remain empty, no compaction. Manual independent toggles preserve original MP upkeep (Accuracy coefficient .2 every 5s, Vicious Stance .4 every 5s), auto-off on insufficient MP; no hold or additional click required. Duelist Tap D Sonic Focus (8), Hold D Sonic Rage (345), shared charge pool; Gladiator D remains Sonic Focus. Supersedes previous inverse mapping and free passive conversions. Exact runtime cost handler, auxiliary schema/generator and Unity tests pending. Slots 3/4 unassigned.


### Decision 154 — Passive stationary recovery (owner approved)
All eligible skills whose original purpose is stationary/resting HP or MP recovery, including Relax (226) and Vital Force (148), become permanent passive resource regeneration modifiers, active in and out of combat, with no MP upkeep, sitting, immobility, manual activation or action slot. Preserve original resource identity and class eligibility; do not grant Relax to Dark Fighter. This supersedes the out-of-combat restriction in decision 121 and the recovery-toggle review in decision 149. Existing Relax baseline +5 HP per original three-second tick remains the initial rate (+5/3 HP/s); Vital Force magnitude and acquisition require source verification. Existing base recovery replacement and Esprit running condition remain unchanged. Combat toggles and active combat heals/drains are excluded. Machine-readable records, reference calculator, generated tables and Unity integration/tests must be synchronized; documentation approval is not runtime validation.


### Decision 154 — Owner revision (supersedes previous decision 154)
Remove globally skills designed exclusively for stationary/resting resource recovery, including Relax (226) and Vital Force (148). They grant no passive or active effects, consume no slots and are not converted to combat regeneration. Applies to all races and classes, including Human and Orc Fighter Relax and all Vital Force lineages. Rationale: Recall and base recovery replace MMORPG downtime; permanent combat regeneration would introduce an unintended racial/class advantage. Preserve natural regeneration, Fast HP Recovery, Focus Mind and Esprit (original running condition), and combat heals/drains. Supersedes all earlier Relax grants, rates and passive inheritance references and the previous decision 154; historical source values remain evidence only. No nerf coefficients approved. Structured records, generated matrices, reference calculator and Unity must be synchronized and tested before implementation is considered complete.


### Decision 155 — Non-applicable system passives (owner approved)
Globally exclude Acrobat (173), Boost Breath (195), Quiver of Holding (418), Lucky (194), Expertise (239), Create Common Item (1320), and Divine Inspiration (1405), because their original fall damage, underwater breathing, inventory, early penalties, grade penalties, crafting and buff-cap systems are not applicable to the MOBA. No substitute combat bonuses, talent grants or slots. Preserve source records as historical evidence. This supersedes the applicability review in decision 149 for these IDs. Does not exclude Acrobatic Move or other genuine combat passives. Synchronize structured records, generated matrices and Unity; implementation and tests remain pending.


### Decision 156 — Holy Armor auxiliary control (owner approved)
Paladin and Phoenix Knight use auxiliary key 1 for Holy Armor (197) when its talent is selected. Neither class has Accuracy or Vicious Stance available. Preserve stable Accuracy 1 and Vicious Stance 2 wherever eligible; class-specific toggles may occupy the first otherwise unassigned auxiliary slot without displacing generic skills or dynamically compacting bindings. Holy Armor remains a manual independent MP-consuming toggle with Dark resistance per decision 153. Exact original periodic cost handler remains to be verified. Structured records, generated tables and Unity integration/tests pending.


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


### Decision 254 — Independent Tap/Hold cooldowns (global owner correction)
Tap and Hold share only a physical input slot, never a cooldown. Each distinct skill retains independent cooldown, MP cost, availability and execution checks. Default UI displays the primary (Tap) skill icon and its own radial opacity cooldown overlay. Holding switches display to the secondary skill icon and its own cooldown overlay; execute only if that skill is available, otherwise display its cooldown without execution. On release restore primary icon; both timers continue independently regardless of display. Supersedes all previous shared-slot cooldown statements globally, including Human and Dark Fighter lineages, without changing explicitly fused single skills or shared resource pools. Recalculate Life Leech talent balance without Freezing Strike cooldown contention. Structured/runtime synchronization and UI/input tests pending.


### Decision 256 — Global scope clarification (owner confirmed)
Shared/Unique architecture applies to ALL class trees and races, not only Rogue. Maintain canonical shared skill/effect/talent/control definitions, archetype inheritance and explicit racial/class eligibility, additions, exclusions and overrides. Shared does not imply universal acquisition; preserve pinned Interlude source ranks, conditions and approved MOBA adaptations. Support partially shared abilities and exclusive archetypes without artificial equivalence. Audit existing Human and Dark Elf trees before further racial review; preserve prior approved decisions except explicit owner corrections, surface conflicts for review. Migrate structured records and generators, validate resolved class trees against source and approved design before runtime integration. Architecture migration pending; illustrative archetype taxonomy is not final.


### Decision 257 — Phoenix Knight Shield Mastery tier (owner approved, option A)
Retain Shield Mastery (153) as the shared Human Knight level-15 talent under decision 172, inheriting a selected specialization through descendants. Remove the duplicate level-35 selectable Shield Mastery from Phoenix Knight (90). Preserve natural passive acquisition and block-rate specialization, not shield defense. The cumulative double selection in decision 199 is superseded by 234/257. No replacement for the level-35 choice is approved yet; Wisdom and Health remain natural only under 232. Do not remove natural mastery or alter shield formulas. Structured reconciliation now records the approved tier allocation; legacy generated rows, playable generator and runtime synchronization remain pending.


### Decision 258 — Phoenix Knight Knighthood (owner approved, option A)
Add Knighthood (429) as one level-35 Phoenix Knight (90) talent using the same approved specialization as Shillien Templar (253): double the natural P.Def and shield-defense contribution, preserve the heavy-armor and equipped-shield predicates, and do not modify shield block rate. Preserve natural eligibility and rank progression. Shield Mastery remains a distinct shared level-15 talent under 257; no duplicate. This fills one of the three vacated level-35 choices; two remain unfilled. The audit links the choice to the retired duplicate Shield Mastery for traceability, not positional ordering. Balance validation, legacy generated row and runtime synchronization pending.


### Decision 259 — Phoenix Knight Magic Resistance (owner approved, option A)
Add Magic Resistance (147) as a level-35 Phoenix Knight (90) talent by reusing the approved specialization in decisions 200 and 206: add 100% of the natural flat M.Def contribution, retaining natural eligibility and rank progression, not doubling the whole character stat. It is distinct from Knighthood physical/shield defense (258) and Shield Mastery block chance (257). Two of three level-35 talent alternatives now approved; the final alternative remains pending. Natural Wisdom and Health remain unchanged, not selectable. Balance validation, legacy generated row and runtime synchronization pending.


### Decision 260 — Phoenix Knight Sword Blunt Mastery (owner approved, option A)
Add Sword Blunt Mastery (217) as the final level-35 Phoenix Knight (90) talent by reusing the approved Shillien Knight specialization in 208: add 100% of natural flat P.Atk contribution, preserving sword/blunt equipment predicate, actual ancestry and rank progression. Do not double total P.Atk. Phoenix Knight level-35 mutually exclusive choices are now Knighthood (429), Magic Resistance (147) and Sword Blunt Mastery (217). Shield Mastery remains level 15 only; Wisdom and Health remain natural only. All three talent choices approved; this does not complete active control, balance, playable generation or runtime review.


### Decision 261 — Hell Knight Knighthood (owner approved, option A)
Add Knighthood (429) as a level-35 Hell Knight (91) talent by reusing the shared specialization approved for Shillien Templar and Phoenix Knight (253/258). Double the natural P.Def and shield-defense contribution, preserving heavy armor and equipped shield predicates, natural ranks and distinct Shield Mastery block-rate mechanics. Retain the existing Magic Resistance talent (200). The final level-35 alternative remains pending. Wisdom and Health stay natural only. Balance, playable generator and legacy runtime synchronization pending.


### Decision 262 — Hell Knight Sword Blunt Mastery (owner approved, option A)
Add Sword Blunt Mastery (217) as the final level-35 Hell Knight (91) talent, reusing the specialization approved in 208/260: add 100% of natural flat P.Atk contribution, preserving sword/blunt predicate and natural rank progression without doubling total P.Atk. Hell Knight level-35 mutually exclusive choices are Magic Resistance (147), Knighthood (429) and Sword Blunt Mastery (217). Preserve earlier Shield Mastery and natural Wisdom/Health. All three choices approved; control review, balance and playable generator/runtime sync remain pending.


### Decision 263 — Duelist Dual Weapon Mastery (owner approved, option A)
Add Dual Weapon Mastery (144) as a level-35 Duelist (88) talent, reusing the specialization in 208/231 approved for Bladedancer: add 100% of the natural flat P.Atk contribution, retaining dual-sword equipment predicate and actual natural rank progression. No whole-stat multiplier. Preserve Skill Mastery, natural Wisdom and Health; one tier-35 alternative remains pending. The shared rule is referenced by both archetype records. Balance, playable generator and runtime synchronization pending.


### Decision 264 — Gladiator/Duelist adaptive Armor Mastery (owner approved, revised option C)
Preserve both light and heavy armor choices in the Gladiator/Duelist lineage. The final level-35 Duelist (88) talent is one adaptive Armor Mastery specialization referencing natural Light Armor Mastery (227) and Heavy Armor Mastery (231). Add 100% of the qualifying natural flat P.Def contribution according to equipped armor profile; retain natural evasion without amplification and all original armor eligibility predicates. Never stack both specialization bonuses, never force an armor type at talent selection. Natural source IDs and rank progression remain distinct; the namespaced design key represents one selectable talent, not a third source skill. Mixed/ambiguous equipment classification remains a generator validation item, not an authorization to stack. Duelist level-35 choices: Skill Mastery, Dual Weapon Mastery and combined Armor Mastery. Balance and playable generator/runtime synchronization pending.


### Decision 265 — Dreadnought adaptive Armor Mastery (owner approved, option A)
Reuse the one selectable adaptive Armor Mastery specialization from decision 264 for Dreadnought (89), which naturally supports Light Armor Mastery (227) and Heavy Armor Mastery (231). Apply only the qualifying equipped armor's natural flat P.Def specialization, preserve natural evasion/ranks/predicates, never stack both bonuses and do not lock the player to an armor type. Retain Skill Mastery and earlier Polearm Mastery; one level-35 choice remains. No new numerical tuning or gear classification rule. Balance, generator and runtime integration pending.


### Decision 266 — Dreadnought Final Frenzy (owner approved, option A)
Add Final Frenzy (290) as the final level-35 Dreadnought (89) talent. Add 100% of the existing natural progressive low-HP P.Atk contribution under decision 30, at the same current HP and actual eligible rank. Do not alter the trigger threshold, curve, recovery behavior or whole-character P.Atk; exact natural curve and numerical balance remain pending. Distinct conditional effect from earlier Polearm Mastery. Dreadnought level-35 choices are Skill Mastery, adaptive Armor Mastery and Final Frenzy; natural Wisdom/Health unchanged. Playable generator and runtime synchronization pending.


### Decision 267 — Global no talent range amplification and Sagittarius Archery (owner approved, revised option C)
Globally prohibit amplification of attack or skill cast range through talent specialization. Preserve natural range contributions and inherent source predicates; no artificial range compression. Archery (431) is approved as Sagittarius (92) level-35 talent with +100% of only the natural bow P.Atk contribution; preserve its natural range contribution unchanged. Retain Skill Mastery and Esprit. Long Shot (113) is natural only: retire the extra-range talent specialization previously approved for Phantom Ranger/Ghost Sentinel under decision 209; do not remove natural ranks or baseline archer range. Phantom Ranger level-25 replacement remains pending. Natural range preservation in decision 209 remains binding; only its amplified talent clause is superseded. Existing Snipe's intrinsic temporary range effect as a talent-unlocked active buff requires separate explicit review; no automatic rewrite. Balance and playable generator/runtime synchronization pending.


### Decision 268 — Phantom Ranger Critical Power (owner approved, option A)
Replace the retired level-25 Long Shot talent with Critical Power (193) in Phantom Ranger (37), retained by Ghost Sentinel (109). Reuse decision 211: add 100% of the natural flat physical basic-attack critical damage contribution, preserving actual eligible rank progression and predicates; no extra critical chance, Blow success, lethal probability or range. Pinned Assassin ancestry supports natural eligibility; recover the missing legacy passive reference during generator migration without granting earlier ranks. Bow Mastery and Light Armor Mastery remain the other level-25 choices. Natural Long Shot and natural range remain unchanged under 267. Shared effect definition applies to both Abyss Walker and Phantom Ranger; no new numeric tuning. Balance and legacy/playable generator/runtime synchronization pending.


### Decision 269 — Adventurer Dagger Mastery (owner approved, option A)
Add Dagger Mastery (209) as level-35 Adventurer (93) talent by reusing the approved Abyss Walker specialization in 208: add 100% of the natural flat dagger P.Atk contribution, preserve weapon predicate and actual source rank progression, no whole-stat or Blow/Lethal probability multiplier. Adventurer level-35 choices are Skill Mastery, Acrobatic Move and Dagger Mastery. Natural Wisdom, other natural passives and prior Focus Chance specialization remain unchanged. This completes the reviewed level-35 talent set, not the ongoing Rogue controls/balance/playable generator/runtime review.


### Decision 270 — Ghost Hunter Assassination (owner approved, option A)
Add Assassination (432) as level-35 Ghost Hunter (108) talent. Specialize only its natural Blow success contribution by adding 100% of that contribution, preserving applicable skill/weapon predicates, probability bounds and natural rank eligibility. Do not double the whole probability, grant guaranteed Blow success, amplify Lethal probability, change range or increase its natural dagger P.Atk contribution. Dagger Mastery and Critical Power remain distinct tier-25 choices. Ghost Hunter level-35 choices are Skill Mastery, Acrobatic Move and Assassination. Natural Wisdom unchanged; exact formula and balance validation, legacy generator and runtime sync pending.


### Decision 271 — Ghost Sentinel Shadow Sense talent rejected (owner approved option B)
Do not select Shadow Sense (294) for Ghost Sentinel (109) at level 35. Preserve the natural Shadow Sense passive approved in 204/205 (+3 Accuracy during stealth and for three seconds after exit); no additional stealth capability or change to natural effect. Keep Skill Mastery and Acrobatic Move as the two approved level-35 choices, leaving the third vacancy open. Investigate another distinct specialization under 234 and the global prohibition on talent range amplification in 267. No playable grant or balance tuning authorized.


### Decision 272 — Ghost Sentinel Fatal Counter Mastery (owner approved revised option A)
Add authored selectable Fatal Counter Mastery (`talent:fatal-counter-mastery`, linked to existing Fatal Counter 314 on Hold W) only at Ghost Sentinel (109) level 35. Multiply the existing missing-HP damage bonus component by 1.50; base damage unchanged. Evaluate caster HP at release, preserve any-HP usability, bow predicate, MP cost, absence of HP cost, independent cooldown, range, other skills, and existing lethal eligibility. Do not multiply total final damage, confer an extra action, duplicate Bow Mastery or amplify range. The MP reduction proposal is superseded. Skill Mastery, Acrobatic Move and Fatal Counter Mastery are the final reviewed tier-35 options. Natural Wisdom and Shadow Sense remain unchanged. Actual curve, damage ordering and playtest balance, playable generator and runtime integration pending.


### Decision 273 — Hawkeye/Sagittarius Snipe without extra range (owner approved option A)
Keep Snipe (313) as a level-25 selectable active talent for Hawkeye (9), inherited by Sagittarius (92), on Hold D. Remove only the +300 basic attack range effect; additional attack and skill cast range are both zero. Preserve natural archer range including Long Shot and Archery. Keep previously approved P.Atk, Accuracy and Critical Rate effects, bow requirement, MP cost and rank progression, 2s cast, 15s duration, 60s cooldown, independent cooldown from Rapid Shot, mandatory immobility, permitted attacks/skills and no voluntary cancellation. Supersede only the range portion of decisions 143 and 189; apply global rule 267 without an exception. Source evidence retained unchanged. No alternative talent or additional action approved; balance and playable generator/runtime integration pending.


### Decision 274 — Dedicated review of class ultimates (owner approved revised option C)
Distinguish early ordinary defensive skills from late class-defining ultimate abilities. Retain Vengeance (368) provisionally for all four original third-job tanks (decision 316) and defer final design and tuning to a dedicated review of every class's ultimate, including advanced defensive variants such as Sonic Barrier (442). Hell Knight (91) uses Vengeance on R, while Phoenix Knight (90) uses it on D and has a separate R; review those contexts individually rather than assuming both are ultimates. Assess class identity, availability, bindings, effects, duration, cooldown, counterplay, internal synergies and cross-class balance. Preserve global UD/UE exclusions (230). Decision 316 supersedes the earlier Shillien Templar exclusion and restores Eva and Shillien with explicit bindings; tuning remains pending. Ultimate Escape source identity remains unverified. Existing ultimate designs are provisional until the dedicated review; do not mark fighter design or runtime complete.


### Decision 275 — Shared Accuracy and Human Rogue auxiliary inputs (owner approved option A)
Reserve auxiliary 1 for Accuracy (256) wherever eligible, including the reviewed Rogue lineage. In the Human dagger branch Treasure Hunter (8)/Adventurer (93), move selected Focus Chance (356) from auxiliary 1 to 3. In Hawkeye (9)/Sagittarius (92), move selected Hawk Eye (131) from auxiliary 1 to 3. Supersede only the input assignments of 191/192; preserve their existing selected talent gates, effects, timing, MP costs, weapon predicates and talent exclusivity. No new availability, effect stacking rule, passive conversion, talent allocation or dynamic slot compaction approved. Accuracy unlock/eligibility migration and Vicious Stance conflicts remain separate; other class paths unchanged. Human Rogue auxiliary 1 conflict groups resolved; generator/runtime pending.


### Decision 276 — Assassin auxiliary inputs (owner approved option A)
For Assassin (35) and its descendants (36,37,108,109), reserve Accuracy (256) auxiliary 1 and Vicious Stance (312) auxiliary 2 when eligible; move inherited Attack Aura (77) to auxiliary 3 at Assassin promotion, preserving Defense Aura (91) auxiliary 4. This explicit class override supersedes the Attack Aura auxiliary-2 assignment only for the Assassin lineage; Dark Fighter starter and other paths retain their approved bindings. Preserve effects, costs, talent/skill eligibility, natural aura acquisition and no dynamic compaction. No new skills or unlocks authorized by this input decision. All three auxiliary conflict groups resolved; main-bar conflict remains. Generator/runtime pending.


### Decision 277 — Rogue and Assassin shared weapon attack inputs (owner approved option A)
At first profession, Rogue (7) and Assassin (35) retain Q tap Mortal Blow (16, dagger) and W tap Power Shot (56, bow); add Hold W Stunning Shot (101, bow) to both when eligible. Human Rogue alone receives Hold Q Bleed (96, dagger) under the explicit direction in 256. Do not infer Bleed for Assassin or Elf approval. Preserve source rank/acquisition and weapon predicates, independent tap/hold cooldown and MP costs (254). Existing E/D and higher-class specialized kits remain unchanged; no automatic inherited slot override or additional grant. Rapid Shot placement still pending. Generator and runtime integration pending.


### Owner correction associated with decision 278 — Power Break global exclusion (binding owner direction)
Power Break (115) is excluded globally, across every class and race, overriding any historical active, hold, talent, inherited or combination reference. This extends the class-specific exclusion in decision 251; retain the source identity/effect evidence for provenance only. Remove the stale Assassin D binding; D is vacant pending decision 278 on Rapid Shot. Do not alter Hex, Phantom Cubic, Freezing Strike or other independently approved abilities, and do not infer an automatic replacement. No runtime integration yet.


### Decision 278 — First-profession Rapid Shot (owner approved revised option A)
Grant natural Rapid Shot (99), temporary bow-only attack-speed self-buff, on D tap in Human Rogue (7) and Assassin (35) when eligible. Hold D empty; Power Break is globally excluded by the binding owner correction associated with 278 and is not reinstated. Preserve source acquisition/rank predicates, current E skills (Dash and Freezing Strike), prior Q/W bindings (277), and existing specialized descendant layouts, including Hawkeye/Sagittarius D. Independent tap/hold rule remains binding. Numeric cast, duration, reuse and balance validation pending; no automatic extension to Elf or altered descendant grants. This resolves the final reviewed Rogue input conflict, not all skill availability or progression decisions. Generator/runtime pending.


### Decision 279 — Global level-15 Accuracy/Vicious Stance talent pair (owner approved revised option B, expanded scope)
Offer Accuracy (256) and Vicious Stance (312) as mutually exclusive selected talents at level 15, inherited by descendants, in every source-eligible playable lineage. Preserve respective auxiliary 1/2 inputs, existing effects, MP activation/upkeep, natural weapon and acquisition predicates, and one choice per tier. Neither becomes naturally available, nor may either repeat as a later talent in the same ancestry. Verified source eligibility: Warrior (1), Rogue (7), Elven Scout (22), Assassin (35), Orc Raider (45) and their descendants (23 class IDs total). Only Warrior/Rogue/Assassin currently reviewed; Elf/Orc full tree design and availability mapping still require review. Do not grant elsewhere automatically. This supersedes level-25 Vicious Stance offers in Gladiator, Treasure Hunter and Hawkeye after individual replacement review; Warrior Accuracy remains level 15. Review which existing talent to retain in Rogue, Assassin and Warrior, then replace the three vacated tier-25 offers. Eight existing choices affected across six reviewed tiers; no specific retirement or replacement chosen yet. Prior offers preserved as historical inputs until reviewed migration; no playable export or runtime change.


### Decision 280 — Shared talent definitions and passive conversions (owner approved with balance amendment)
Define shared talent identity, effect, offered tier and eligibility once; class trees reference the canonical definition, with explicit unique exceptions only. Convert Accuracy (256), Vicious Stance (312), Holy Armor (197), Guard Stance (288) and Shield Fortress (322) to zero-MP passives with no manual input. Preserve selected talent gates for Accuracy/Vicious Stance (global mutually exclusive level-15 plan 279) and Holy Armor; preserve natural acquisition and equipment predicates for Guard Stance and its Shield Fortress evolution. The latter is one evolving passive, not two stacking grants. Remove activation and recurring MP costs, manual toggling and action slots; preserve unrelated abilities and no dynamic compaction. Riposte Stance (340) and Focus Attack (317) are deliberately unchanged because their tactical modes are distinct. Timed active buffs and shot-resource controls remain unchanged. Owner requires significant individual nerfs before conversion values can be exported; every old magnitude is historical baseline only, not approved passive strength. No automatic extra passive specialization multiplier. Review all five magnitudes case by case, then resume shared tier migrations. Unreviewed future trees still require operation-type audit and design review. No runtime or playable grant yet.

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

### Rivalry opening

Under [decision 306](../history/decisions.md#decision-306--rivalry-at-the-opening-of-a-match-owner-approved), each side sends one randomly selected player to the center for the opening clash. Everyone else leaves from their own base. Teammates can pick the same class. The draw uses player identity, so identical picks remain distinct rivals.

### Team sanctuaries

[Decision 307](../history/decisions.md#decision-307--gated-team-sanctuaries-and-core-approaches) puts a gated recovery area behind each Core. Only that team can enter. Heroes in their sanctuary are immune to hostile attacks and must leave to attack. Restore 10% of maximum HP and MP each second in place of natural regeneration, capped at full. Respawning heroes return with full resources and keep their cooldowns. The two opening rivals bypass this start.

Each lane has its own route through an outpost and a city gate to the defending Core. Match the length of each leg on both sides and keep the camp paths accessible around the towers. Destroy the enemy Core to win. A team wipe leaves both Cores in their current condition.

### Lane defenses on Black Lion’s March

Each outpost and city entrance has a physical gate. Defenders see spectral timber and iron that becomes more transparent as a friendly hero approaches. Attackers see a solid door until it breaks. Even during an allied crossing, the intact gate stops enemies and blocks melee attacks across the threshold. Only the spawn sanctuary uses an energy barrier. An attack order breaches any hostile gate in the way and then resumes. A movement order stops at a hostile gate. The gate and the two flanking towers each have independent health. Breaking the gate opens the passage for the rest of the match. Each surviving tower keeps firing. Destroying a tower leaves its stone base in place.

Use the [HotSixors structure table](https://hots.epixors.com/structures/) for the two defense tiers. The outpost corresponds to a Fort, the city to a Keep. The prototype divides reference durability by 20 and rounds halves up to fit the level-one attack scale. At 55 damage per basic attack, gates take six or seven hits and towers take five or six. These targets are provisional. Compare solo attacks with a push behind a wave.

| Line | Reference gate HP | Reference tower HP | March gate HP | March HP per tower |
|---|---:|---:|---:|---:|
| Outpost | 6,000 | 4,850 | 300 | 243 |
| City | 7,000 | 6,000 | 350 | 300 |

Damage should be visible before the final blow. At zero HP, timber falls away from the passage or the tower collapses onto its own footing. Debris never obstructs movement. Each tower fires for 24 damage every 1.6 seconds while a target is available. Each checks for visible enemies within 21 arena units on every shot. It prefers the closest enemy guard, then the closest exposed enemy hero. Sanctuary protection still applies. Both cities use this rule across all three lanes.

### Lane waves on Black Lion’s March

Both cities send three swordsmen and two archers down each lane together. Swordsmen lead. Guards use the same road in opposite directions, pass through friendly gates and block movement on both teams. They fight nearby enemy guards first, then heroes, lane defenses and the enemy Core. Destroying a gate lets the column through while surviving towers continue firing. A hero can escort a wave to absorb tower shots or cut off enemy reinforcements.

All six opening columns are in position before heroes take control at match time zero. The next wave leaves after 28 seconds and repeats at that interval. Only guards follow the road. Heroes can take open shortcuts to their objectives. Side lanes have no mandatory trip to the rivalry fight. Guards travel four units per second, have 100 HP each and hit for 20 once per second. Swordsmen reach 1.6 units and archers reach five. Body radius is 0.48. All these numbers and the targeting priorities need playtesting.

A fallen guard grants 12 team XP once. A living opposing hero within 14 units on the same lane collects it immediately. Otherwise only the eligible team sees a globe where the guard fell. A living member on that lane can collect it automatically within four units for six seconds. The four-unit reach is provisional. The globe disappears on pickup or expiry. It restores neither health nor mana.

The nearest road centerline determines a hero’s lane at collection time. An exact tie uses the first road in map order. This keeps a single hero from collecting two lanes at a fork and lets a roaming hero change lanes. The local match records lane XP at level one while the progression curve is pending.

The guard attack clips have 46 frames at 30 Hz. Fit each full clip to the one-second playtest interval. The Fineage catalog in `Assets/StreamingAssets/Data/Meta/AnimNotifies/anim-sequence-notifies.tsv` gives `a_guard_MHuman_anim` sword contact at 41.30% of `Atk01_1HS`, bow nock at 10.87% and release at 59.57% of `Atk01_Bow`. The client uses attack speed to determine its cycle. The March cadence remains independent of the visible equipment. For bows use the Fineage `ProjectileFlightTimeCalculator` acceleration of 3,000 Unreal units per second squared from rest. Lock a valid target at release and apply damage on arrival even if the archer dies in flight. A fallen or protected target takes no hit. The timing values are provisional under decision 307.

#### March Court Sorcerers

Both sides use Human Mystic Wind Strike (1177) for the Court Sorcerer's ranged attack. Use the original 600 Unreal unit cast range, about 11.43 arena units at 52.5 units per meter. The separate 1,100 unit effect range does not determine target acquisition.

The playtest fits the three phases of animation combo E (CastMid, CastEnd and MagicShot) into the existing 1.25-second lane attack. Release at the Human Mystic MagicShot marker. A committed shot takes 0.4 seconds to reach the target. Keep the lane unit's own damage and growth. This decision applies only to the March wave unit.

#### Lane captains in the current March playtest

The owner approved promoting the center swordsman every fourth wave on every lane for both teams. The time-zero formation is wave 1. Captains are tougher, award more XP and buff nearby soldiers. Use Royal Guard A, the model worn by Sir Kristof Rodemai, as the visual reference.

The current Unity playtest runs on 30-second waves with three swordsmen, a Court Sorcerer and three archers before any eligible catapult. The first promotion is at 1:30 and repeats every two minutes. The captain occupies the existing center slot.

Initial implementation values for playtesting are 50% more health and 25% more base damage than the same-minute swordsman, with the same range and attack interval. The captain pays 18 base shared XP through the existing lane award, including the current 2.5% growth per completed minute through minute 30. Within six arena units, a living captain grants 10% damage against units to allied swordsmen, archers and Court Sorcerers on the same lane. The bonus does not stack and is checked at hit resolution. It excludes damage to structures.
