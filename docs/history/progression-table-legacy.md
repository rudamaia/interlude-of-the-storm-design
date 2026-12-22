# Historical progression matrix — pre-resolver snapshot

**Archived pre-resolver snapshot.** This file preserves the former progression table for historical comparison. Its chronological override labels and generator-delimited rows are not current design authority. Use the current resolver-generated [progression matrix](../../PROGRESSION-TABLE.md) and scoped Shared records.

**Current override #298:** [Hawkeye and Sagittarius use the current archer layout](../../docs/design/human-fighter.md). Planted Symbols are excluded globally. The historical generator rows below preserve the legacy snapshot.

**Current override #294:** Only Gladiator/Duelist can choose Light or Heavy. Former dual-permission classes are Light-only; existing Heavy-only tanks remain Heavy-only. See Shared/global-design-rules.json#rules.armorEligibility for the canonical current rule, including Dreadnought talent eligibility. Historical gear rows remain source evidence.

**Current override #293:** Human Knight keeps Power Strike Q (Sword/Blunt), Aggression W, Shield Stun E; Paladin retains those and uses Holy Blessing/Sacrifice on D tap/hold. Dark Avenger and third jobs retain their existing full kits. See [Decision 293](../../docs/history/decisions.md). Historical rows below do not supersede this overlay.

**Current override #292:** view the [shared self-buff policy](../../docs/design/self-buff-families.md), which supersedes legacy aura, War Cry, Rapid Shot and Reflect Damage slot/effect entries. This historical matrix and the legacy roster are not a current executable export.

Both fighter trees use the [approved equipment catalog](../../fighter-gear.tsv). Class restrictions apply at every grade.

## Current approved talent migration (decisions 285–291)

The following rows supersede older talent lists. Choose only one talent per tier; choices are inherited. Natural passives remain unchanged. The [canonical migration overlay](../../Shared/fighter-reconciliation-rules.json) is authoritative over historical roster/generator input until playable integration.

| Class | Tier | Previous effective offers | Current offers |
|---|---:|---|---|
| Rogue | 15 | Boost Evasion / Critical Chance / Quick Step | Accuracy / Vicious Stance / Quick Step |
| Assassin | 15 | Quick Step / Boost Evasion / Esprit | Accuracy / Vicious Stance / Quick Step |
| Warrior | 15 | Boost HP / Fast HP Recovery / Accuracy | Accuracy / Vicious Stance / Boost HP |
| Gladiator | 25 | Sonic Move / Vicious Stance / Lionheart | Sonic Move / Final Frenzy / Lionheart |
| Treasure Hunter | 25 | Esprit / Focus Chance / Vicious Stance | Esprit / Focus Chance / Critical Chance |
| Hawkeye | 25 | Snipe / Vicious Stance / Hawk Eye | Snipe / Critical Chance / Hawk Eye |
| Abyss Walker | 25 | Dagger Mastery / Critical Power / Light Armor Mastery | Dagger Mastery / Esprit / Light Armor Mastery |
| Phantom Ranger | 25 | Bow Mastery / Critical Power / Light Armor Mastery | Bow Mastery / Esprit / Light Armor Mastery |

Accuracy and Vicious Stance are selected zero-MP passives. Shared offer sets and magnitudes are canonical in [global design rules](../../Shared/global-design-rules.json); the critical-damage family cannot be selected across multiple tiers. No playable changes yet. The delimited generated sections below retain the legacy snapshot until the sibling Unity generators are reconciled; do not use their historical talent cells as current offers.

<!-- HUMAN-FIGHTER:BEGIN -->

## Human Fighter

The equipment column shows legal configurations for each transfer. See the [equipment catalog](../../HumanFighter/GEAR.md) for the named gear and its Interlude IDs.

| Level | Grade | Class / parent | Active kit | Automatic passives | Talent milestone / choices | Equipment |
|---|---|---|---|---|---|---|
|1|NG|Human Fighter|Q Power Strike (Sword/Blunt/Greatsword) · Q Mortal Blow (Dagger) · Q Power Shot (Bow)|Weapon Mastery, Armor Mastery, Relax|5 — Boost Attack Speed / Boost HP / Boost Evasion|Sword/Blunt/Greatsword/Polearm/Dagger/Bow, Light/Heavy, optional shield with sword/blunt|
|10|D|Warrior / Human Fighter|Q Power Smash (Sword/Blunt/Greatsword) · Q Wild Sweep (Polearm) · W Stun Attack (Blunt) · E War Cry · D Battle Roar|Polearm Mastery, Relax, Light Armor Mastery, Heavy Armor Mastery, Sword Blunt Mastery|15 — Boost HP / Fast HP Recovery / Accuracy|Sword/Blunt/Greatsword/Polearm, Light/Heavy, optional shield with sword/blunt|
|10|D|Human Knight / Human Fighter|Q Aggression · W Shield Stun · E Guard Stance|Shield Mastery, Relax, Heavy Armor Mastery|15 — Shield Mastery / Focus Mind / Deflect Arrow|Sword/Blunt, Heavy, required shield|
|10|D|Rogue / Human Fighter|Q Mortal Blow (Dagger) · W Power Shot (Bow) · E Dash|Bow Mastery, Dagger Mastery, Relax, Light Armor Mastery|15 — Boost Evasion / Critical Chance / Quick Step|Dagger/Bow, Light/Heavy|
|20|C|Gladiator / Warrior|Q Triple Slash (0–1 charges) · Q Double Sonic Slash (2 charges) · Q Triple Sonic Slash (3+ charges) · W Sonic Blaster · E War Cry · D Sonic Focus|Dual Weapon Mastery, Relax, Light Armor Mastery, Heavy Armor Mastery, Final Frenzy|25 — Sonic Move / Vicious Stance / Lionheart|Dual, Light/Heavy|
|20|C|Warlord / Warrior|Q Whirlwind · W Thunder Storm · E Provoke · D Battle Roar|Polearm Mastery, Relax, Light Armor Mastery, Heavy Armor Mastery, Final Frenzy|25 — Thrill Fight / Lionheart / Polearm Mastery|Polearm, Light/Heavy|
|20|C|Paladin / Human Knight|Q Aggression · W Shield Stun · E Holy Blessing · Hold E Sacrifice · D Ultimate Defense|Shield Mastery, Relax, Heavy Armor Mastery, Final Fortress|25 — Majesty / Holy Armor / Sanctuary|Sword/Blunt, Heavy, required shield|
|20|C|Dark Avenger / Human Knight|Q Aggression · W Shield Stun · E Drain Health · D Summon Dark Panther|Shield Mastery, Relax, Heavy Armor Mastery, Final Fortress|25 — Reflect Damage / Judgment / Lionheart|Sword/Blunt, Heavy, required shield|
|20|C|Treasure Hunter / Rogue|Q Deadly Blow · W Backstab · E Dash · D Trick|Critical Chance, Boost Attack Speed, Quick Step, Critical Power, Boost Evasion, Dagger Mastery, Relax, Light Armor Mastery|25 — Esprit / Focus Chance / Vicious Stance|Dagger, Light/Heavy|
|20|C|Hawkeye / Rogue|Q Power Shot · W Stunning Shot · E Double Shot · D Rapid Shot · Hold D Snipe (talent)|Long Shot, Critical Chance, Quick Step, Boost Evasion, Bow Mastery, Relax, Light Armor Mastery|25 — Snipe / Vicious Stance / Hawk Eye|Bow, Light/Heavy|
|30|B|Duelist / Gladiator|Q Triple Slash (0–1 charges) · Q Double Sonic Slash (2 charges) · Q Triple Sonic Slash (3+ charges) · W Sonic Blaster · E Riposte Stance · D Sonic Rage · Hold D Sonic Focus · R Sonic Barrier|Dual Weapon Mastery, Relax, Light Armor Mastery, Heavy Armor Mastery, Final Frenzy, Master of Combat|35 — Skill Mastery / Wisdom / Health|Dual, Light/Heavy|
|30|B|Dreadnought / Warlord|Q Whirlwind · W Shock Blast · E Provoke · D Battle Roar · R Earthquake|Polearm Mastery, Relax, Light Armor Mastery, Heavy Armor Mastery, Final Frenzy, Master of Combat|35 — Skill Mastery / Wisdom / Health|Polearm, Light/Heavy|
|30|B|Phoenix Knight / Paladin|Q Aggression · W Shield Stun · Hold W Shield Slam · E Holy Blessing · Hold E Touch of Life · D Vengeance · R Soul of the Phoenix|Shield Mastery, Relax, Heavy Armor Mastery, Final Fortress, Knighthood|35 — Wisdom / Health / Shield Mastery|Sword/Blunt, Heavy, required shield|
|30|B|Hell Knight / Dark Avenger|Q Aggression · W Shield Stun · Hold W Shield Slam · E Touch of Death · D Summon Dark Panther · R Vengeance|Shield Mastery, Relax, Heavy Armor Mastery, Final Fortress, Knighthood|35 — Wisdom / Health / Magic Resistance|Sword/Blunt, Heavy, required shield|
|30|B|Sagittarius / Hawkeye|Q Power Shot · W Stunning Shot · Hold W Hamstring Shot · E Lethal Shot · D Rapid Shot · Hold D Snipe (talent) · R Symbol of the Sniper|Long Shot, Critical Chance, Quick Step, Boost Evasion, Bow Mastery, Relax, Light Armor Mastery, Archery|35 — Skill Mastery / Wisdom / Esprit|Bow, Light/Heavy|
|30|B|Adventurer / Treasure Hunter|Q Lethal Blow · W Backstab · E Dash · D Bluff · R Mirage|Critical Chance, Boost Attack Speed, Quick Step, Critical Power, Boost Evasion, Dagger Mastery, Relax, Light Armor Mastery, Assassination|35 — Skill Mastery / Wisdom / Acrobatic Move|Dagger, Light/Heavy|
|35|A|All Human Fighter third jobs|Existing kit|Inherited|Choose one of the three level-35 talents above|A-grade choices for the equipped class|
|40|S|All Human Fighter third jobs|Existing kit|Inherited|Previous choices persist|S-grade choices for the equipped class|

See the [Human Fighter rules](../../docs/design/human-fighter.md) for stance, targeting and talent effects. The [item matrix](../../HumanFighter/GEAR.md) lists each grade and shield option.

<!-- HUMAN-FIGHTER:END -->

Passive inheritance: Automatic passives of the same name evolve in rank without duplicate stacking; generic masteries are replaced by specialized masteries, and incompatible equipment masteries have no effect. Selected talent bonuses are independent permanent ranks. Relax persists throughout the tree.
Sanctuary: Hate (and Phoenix Knight Vengeance) applies ally-only outgoing damage reduction, persisting beyond taunt; numerical parameters deferred.

Dark Avenger/Hell Knight Panther death behavior: On owner death, an existing Panther continues attacking its current target until that target dies or the owner respawns at base. If already idle, or once its target dies, it remains stationary and passive, acquiring no new targets or retaliating. In-place resurrection restores owner control of the surviving Panther; base respawn despawns it. Applies to Dark Avenger and Hell Knight.

Final Frenzy (Gladiator/Warlord and descendants) progressively increases P.Atk below an HP threshold; Final Fortress (Paladin/Dark Avenger and descendants) progressively increases P.Def below an HP threshold. Both are automatic, with bonuses decreasing as HP recovers; thresholds, curves and magnitudes deferred.

Accuracy talent increases physical basic-attack accuracy with any compatible weapon; it does not modify skill-specific hit formulas. Persists through all Warrior descendants.

Battle Roar (Warrior, Warlord, Dreadnought): activation temporarily increases maximum HP and heals; healing can reach the temporary cap. On expiry restore normal maximum HP and clamp current HP to that cap without additional damage or removal of healing below the cap. Repeated activations do not stack maximum HP bonuses. Thrill Fight retains its activation trigger.

Sonic Charges: one shared expiration timer refreshed on successful charge generation or consumption; expiration clears all charges. Leaving combat does not immediately clear charges. Gladiator-to-Duelist evolution preserves charges; death clears them. Sonic Focus/Rage respect capacity. Timer duration, capacity and skill costs deferred to balance. This is approved MOBA behavior, not a claim of exact retail expiration semantics.

Provoke PvP vulnerability applies to polearm basic attacks and offensive polearm skills (Whirlwind, Thunder Storm, Shock Blast, Earthquake), from the caster or allied polearm users; not universal damage amplification. PvE aggro and Lionheart trigger unchanged.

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

<!-- DARK-FIGHTER:BEGIN -->

## Dark Fighter

The equipment column shows legal configurations for each transfer. See the [equipment catalog](../../DarkFighter/GEAR.md) for the named gear and its Interlude IDs.

| Level | Grade | Class / parent | Active kit | Automatic passives | Talent milestone / choices | Equipment |
|---|---|---|---|---|---|---|
|1|NG|Dark Fighter|Q Power Strike (Sword/Blunt/Greatsword) · Q Mortal Blow (Dagger) · Q Power Shot (Bow) · W Drain Health|Weapon Mastery, Armor Mastery|5 — Attack Aura / Defense Aura / Shadow Sense|Sword/Blunt/Greatsword/Polearm/Dagger/Bow, Light/Heavy, optional shield with sword/blunt|
|10|D|Palus Knight / Dark Fighter|Q Aggression · W Drain Health · E Sting (Sword) · Hold E Freezing Strike · D Ultimate Defense|Magic Resistance, Shield Mastery, Focus Mind, Sword Blunt Mastery, Heavy Armor Mastery|15 — Magic Resistance / Focus Mind / Heavy Armor Mastery|Sword/Blunt, Heavy, required shield|
|10|D|Assassin / Dark Fighter|Q Mortal Blow (Dagger) · W Power Shot (Bow) · E Freezing Strike (Dagger/Bow) · D Power Break (Dagger/Bow)|Bow Mastery, Dagger Mastery, Light Armor Mastery|15 — Quick Step / Boost Evasion / Esprit|Dagger/Bow, Light/Heavy|
|20|C|Shillien Knight / Palus Knight|Q Aggression · Hold Q Aura of Hate · W Life Leech · E Sting (Sword) · Hold E Freezing Strike · D Summon Vampiric Cubic · Hold D Summon Phantom Cubic|Cubic Mastery, Magic Resistance, Shield Mastery, Focus Mind, Sword Blunt Mastery, Heavy Armor Mastery, Final Fortress, Aegis|25 — Shield Mastery / Sword Blunt Mastery / Final Fortress|Sword/Blunt, Heavy, required shield|
|20|C|Bladedancer / Palus Knight|Q Arrest · W Hex · E Sting (Dual) · Hold E Demonic Blade Dance (Dual) · D Dance of Fury (Dual) · Hold D Dance of Concentration (Dual)|Dual Weapon Mastery, Magic Resistance, Focus Mind, Heavy Armor Mastery|25 — Dual Weapon Mastery / Dance of Fire / Dance of the Vampire|Dual, Heavy/Light|
|20|C|Abyss Walker / Assassin|Q Deadly Blow (Dagger) · W Backstab (Dagger) · E Blinding Blow (Dagger) · D Hex (Dagger) · Hold D Trick (Dagger)|Dagger Mastery, Light Armor Mastery, Quick Step, Boost Evasion, Critical Power|25 — Dagger Mastery / Critical Power / Light Armor Mastery|Dagger, Light/Heavy|
|20|C|Phantom Ranger / Assassin|Q Stunning Shot (Bow) · W Double Shot (Bow) · Hold W Fatal Counter (Bow) · E Freezing Strike (Bow) · D Hex (Bow) · Hold D Dead Eye (Bow)|Bow Mastery, Light Armor Mastery, Quick Step, Boost Evasion, Long Shot|25 — Bow Mastery / Long Shot / Light Armor Mastery|Bow, Light/Heavy|
|30|B|Shillien Templar / Shillien Knight|Q Aggression · Hold Q Vengeance · W Life Leech · E Sting (Sword) · Hold E Shield Bash · D Summon Vampiric Cubic · Hold D Summon Phantom Cubic · R Lightning Strike|Cubic Mastery, Magic Resistance, Shield Mastery, Focus Mind, Sword Blunt Mastery, Heavy Armor Mastery, Final Fortress, Aegis, Knighthood|35 — Wisdom / Health / Knighthood|Sword/Blunt, Heavy, required shield|
|30|B|Spectral Dancer / Bladedancer|Q Arrest · W Hex · E Sting (Dual) · Hold E Demonic Blade Dance (Dual) · D Dance of Fury (Dual) · Hold D Siren's Dance (Dual) · R Dance of Medusa (Dual)|Dual Weapon Mastery, Magic Resistance, Focus Mind, Heavy Armor Mastery, Inner Rhythm|35 — Wisdom / Health / Inner Rhythm|Dual, Heavy/Light|
|30|B|Ghost Hunter / Abyss Walker|Q Lethal Blow (Dagger) · W Backstab (Dagger) · E Blinding Blow (Dagger) · D Hex (Dagger) · Hold D Bluff (Dagger) · R Counterattack (Dagger)|Dagger Mastery, Light Armor Mastery, Quick Step, Boost Evasion, Critical Power, Assassination|35 — Skill Mastery / Wisdom / Acrobatic Move|Dagger, Light/Heavy|
|30|B|Ghost Sentinel / Phantom Ranger|Q Stunning Shot (Bow) · W Lethal Shot (Bow) · Hold W Fatal Counter (Bow) · E Hamstring Shot (Bow) · D Hex (Bow) · Hold D Dead Eye (Bow) · R Evade Shot (Bow)|Bow Mastery, Light Armor Mastery, Quick Step, Boost Evasion, Long Shot, Archery|35 — Skill Mastery / Wisdom / Acrobatic Move|Bow, Light/Heavy|
|35|A|All Dark Fighter third jobs|Existing kit|Inherited|Choose one of the three level-35 talents above|A-grade choices for the equipped class|
|40|S|All Dark Fighter third jobs|Existing kit|Inherited|Previous choices persist|S-grade choices for the equipped class|

See the [Dark Fighter rules](../../docs/design/dark-fighter.md) for stance, targeting and talent effects. The [item matrix](../../DarkFighter/GEAR.md) lists each grade and shield option.

<!-- DARK-FIGHTER:END -->


## HP/MP growth — decision 116
Owner approved C2 mapping MOBA 1/10/20/30/40 to Interlude 1/20/40/68/80, piecewise linear effective level. Normalize intermediate growth segments to meet the next class base anchor continuously, preserving source endpoints and no artificial promotion bonus. For a segment of length N, source base B, increment A and next base C, use M=2*(C-B-A*N)/(N*(N+1)); evaluate B+A*n+M*n*(n+1)/2. Keep final segment source coefficient. Third-job kit unlock at MOBA 30 does not move the original growth boundary at effective level 76. Apply racial CON/MEN multipliers separately; preserve resource percentages. No CP. See [HP-MP-GROWTH.md](../../docs/balance/hp-mp-growth.md). This is a MOBA adaptation, not verified retail data. Dark Fighter numeric validation and Unity integration remain pending.


117. Owner approved delayed class transfer resource behavior: team level and natural HP/MP growth continue while the current class remains active. On transfer recalculate maxima for the selected class at current effective level and preserve current HP/MP percentages, without bonus healing, shot refill or cooldown reset. Implementation proposal (not separately owner-approved): extend the current normalized segment beyond its next growth anchor using its terminal derivative, rather than extrapolating quadratic acceleration; verify against all legal delayed-transfer routes before adoption. Shared ancestry segments have identical next base anchors in the current Fighter dataset. Decision 116 on-time tables remain unchanged. HP/MP growth design baseline complete for both Fighter races; independent coefficient corroboration and Unity implementation/tests remain outstanding. Regeneration and skill/equipment modifiers are separate balance work.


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


### Decision 257 — Phoenix Knight Shield Mastery tier (owner approved, option A)
Retain Shield Mastery (153) as the shared Human Knight level-15 talent under decision 172, inheriting a selected specialization through descendants. Remove the duplicate level-35 selectable Shield Mastery from Phoenix Knight (90). Preserve natural passive acquisition and block-rate specialization, not shield defense. The cumulative double selection in decision 199 is superseded by 234/257. No replacement for the level-35 choice is approved yet; Wisdom and Health remain natural only under 232. Do not remove natural mastery or alter shield formulas. Structured reconciliation now records the approved tier allocation; legacy generated rows, playable generator and runtime synchronization remain pending.

Effective correction to the generated legacy table: Phoenix Knight's old level-35 Wisdom / Health / Shield Mastery entries are not selectable. The three replacements remain pending; the generated section is historical until the playable generator is synchronized.


### Decision 258 — Phoenix Knight Knighthood (owner approved, option A)
Add Knighthood (429) as one level-35 Phoenix Knight (90) talent using the same approved specialization as Shillien Templar (253): double the natural P.Def and shield-defense contribution, preserve the heavy-armor and equipped-shield predicates, and do not modify shield block rate. Preserve natural eligibility and rank progression. Shield Mastery remains a distinct shared level-15 talent under 257; no duplicate. This fills one of the three vacated level-35 choices; two remain unfilled. The audit links the choice to the retired duplicate Shield Mastery for traceability, not positional ordering. Balance validation, legacy generated row and runtime synchronization pending.

Effective level-35 Phoenix Knight choices: Knighthood / pending / pending. Legacy generated table remains historical until playable generator synchronization.


### Decision 259 — Phoenix Knight Magic Resistance (owner approved, option A)
Add Magic Resistance (147) as a level-35 Phoenix Knight (90) talent by reusing the approved specialization in decisions 200 and 206: add 100% of the natural flat M.Def contribution, retaining natural eligibility and rank progression, not doubling the whole character stat. It is distinct from Knighthood physical/shield defense (258) and Shield Mastery block chance (257). Two of three level-35 talent alternatives now approved; the final alternative remains pending. Natural Wisdom and Health remain unchanged, not selectable. Balance validation, legacy generated row and runtime synchronization pending.

Effective Phoenix Knight level-35 choices: Knighthood / Magic Resistance / pending. The legacy generated table remains historical until generator synchronization.


### Decision 260 — Phoenix Knight Sword Blunt Mastery (owner approved, option A)
Add Sword Blunt Mastery (217) as the final level-35 Phoenix Knight (90) talent by reusing the approved Shillien Knight specialization in 208: add 100% of natural flat P.Atk contribution, preserving sword/blunt equipment predicate, actual ancestry and rank progression. Do not double total P.Atk. Phoenix Knight level-35 mutually exclusive choices are now Knighthood (429), Magic Resistance (147) and Sword Blunt Mastery (217). Shield Mastery remains level 15 only; Wisdom and Health remain natural only. All three talent choices approved; this does not complete active control, balance, playable generation or runtime review.

Effective Phoenix Knight level-35 talent set: Knighthood / Magic Resistance / Sword Blunt Mastery. Legacy generated row remains historical until playable generator sync.


### Decision 261 — Hell Knight Knighthood (owner approved, option A)
Add Knighthood (429) as a level-35 Hell Knight (91) talent by reusing the shared specialization approved for Shillien Templar and Phoenix Knight (253/258). Double the natural P.Def and shield-defense contribution, preserving heavy armor and equipped shield predicates, natural ranks and distinct Shield Mastery block-rate mechanics. Retain the existing Magic Resistance talent (200). The final level-35 alternative remains pending. Wisdom and Health stay natural only. Balance, playable generator and legacy runtime synchronization pending.

Effective Hell Knight level-35 talent choices: Magic Resistance / Knighthood / pending; legacy generated row remains historical until generator sync.


### Decision 262 — Hell Knight Sword Blunt Mastery (owner approved, option A)
Add Sword Blunt Mastery (217) as the final level-35 Hell Knight (91) talent, reusing the specialization approved in 208/260: add 100% of natural flat P.Atk contribution, preserving sword/blunt predicate and natural rank progression without doubling total P.Atk. Hell Knight level-35 mutually exclusive choices are Magic Resistance (147), Knighthood (429) and Sword Blunt Mastery (217). Preserve earlier Shield Mastery and natural Wisdom/Health. All three choices approved; control review, balance and playable generator/runtime sync remain pending.

Effective Hell Knight level-35 choices: Magic Resistance / Knighthood / Sword Blunt Mastery. Legacy generated row remains historical until playable generator synchronization.


### Decision 263 — Duelist Dual Weapon Mastery (owner approved, option A)
Add Dual Weapon Mastery (144) as a level-35 Duelist (88) talent, reusing the specialization in 208/231 approved for Bladedancer: add 100% of the natural flat P.Atk contribution, retaining dual-sword equipment predicate and actual natural rank progression. No whole-stat multiplier. Preserve Skill Mastery, natural Wisdom and Health; one tier-35 alternative remains pending. The shared rule is referenced by both archetype records. Balance, playable generator and runtime synchronization pending.

Effective Duelist level-35 talent set: Skill Mastery / Dual Weapon Mastery / pending. Legacy generated row remains historical until playable generator synchronization.


### Decision 264 — Gladiator/Duelist adaptive Armor Mastery (owner approved, revised option C)
Preserve both light and heavy armor choices in the Gladiator/Duelist lineage. The final level-35 Duelist (88) talent is one adaptive Armor Mastery specialization referencing natural Light Armor Mastery (227) and Heavy Armor Mastery (231). Add 100% of the qualifying natural flat P.Def contribution according to equipped armor profile; retain natural evasion without amplification and all original armor eligibility predicates. Never stack both specialization bonuses, never force an armor type at talent selection. Natural source IDs and rank progression remain distinct; the namespaced design key represents one selectable talent, not a third source skill. Mixed/ambiguous equipment classification remains a generator validation item, not an authorization to stack. Duelist level-35 choices: Skill Mastery, Dual Weapon Mastery and combined Armor Mastery. Balance and playable generator/runtime synchronization pending.

Effective Duelist level-35 talent set: Skill Mastery / Dual Weapon Mastery / Armor Mastery (Light/Heavy). Legacy generated row remains historical until playable generator synchronization.


### Decision 265 — Dreadnought adaptive Armor Mastery (owner approved, option A)
Reuse the one selectable adaptive Armor Mastery specialization from decision 264 for Dreadnought (89), which naturally supports Light Armor Mastery (227) and Heavy Armor Mastery (231). Apply only the qualifying equipped armor's natural flat P.Def specialization, preserve natural evasion/ranks/predicates, never stack both bonuses and do not lock the player to an armor type. Retain Skill Mastery and earlier Polearm Mastery; one level-35 choice remains. No new numerical tuning or gear classification rule. Balance, generator and runtime integration pending.

Effective Dreadnought level-35 choices: Skill Mastery / Armor Mastery (Light/Heavy) / pending. Legacy generated row remains historical until generator sync.


### Decision 266 — Dreadnought Final Frenzy (owner approved, option A)
Add Final Frenzy (290) as the final level-35 Dreadnought (89) talent. Add 100% of the existing natural progressive low-HP P.Atk contribution under decision 30, at the same current HP and actual eligible rank. Do not alter the trigger threshold, curve, recovery behavior or whole-character P.Atk; exact natural curve and numerical balance remain pending. Distinct conditional effect from earlier Polearm Mastery. Dreadnought level-35 choices are Skill Mastery, adaptive Armor Mastery and Final Frenzy; natural Wisdom/Health unchanged. Playable generator and runtime synchronization pending.

Effective Dreadnought level-35 talent set: Skill Mastery / Armor Mastery (Light/Heavy) / Final Frenzy. Legacy generated row remains historical until generator sync.


### Decision 267 — Global no talent range amplification and Sagittarius Archery (owner approved, revised option C)
Globally prohibit amplification of attack or skill cast range through talent specialization. Preserve natural range contributions and inherent source predicates; no artificial range compression. Archery (431) is approved as Sagittarius (92) level-35 talent with +100% of only the natural bow P.Atk contribution; preserve its natural range contribution unchanged. Retain Skill Mastery and Esprit. Long Shot (113) is natural only: retire the extra-range talent specialization previously approved for Phantom Ranger/Ghost Sentinel under decision 209; do not remove natural ranks or baseline archer range. Phantom Ranger level-25 replacement remains pending. Natural range preservation in decision 209 remains binding; only its amplified talent clause is superseded. Existing Snipe's intrinsic temporary range effect as a talent-unlocked active buff requires separate explicit review; no automatic rewrite. Balance and playable generator/runtime synchronization pending.

Effective Sagittarius level-35 choices: Skill Mastery / Esprit / Archery (P.Atk only). Phantom Ranger level-25 choices: Bow Mastery / pending replacement / Light Armor Mastery. Legacy generated rows remain historical until playable generator sync.


### Decision 268 — Phantom Ranger Critical Power (owner approved, option A)
Replace the retired level-25 Long Shot talent with Critical Power (193) in Phantom Ranger (37), retained by Ghost Sentinel (109). Reuse decision 211: add 100% of the natural flat physical basic-attack critical damage contribution, preserving actual eligible rank progression and predicates; no extra critical chance, Blow success, lethal probability or range. Pinned Assassin ancestry supports natural eligibility; recover the missing legacy passive reference during generator migration without granting earlier ranks. Bow Mastery and Light Armor Mastery remain the other level-25 choices. Natural Long Shot and natural range remain unchanged under 267. Shared effect definition applies to both Abyss Walker and Phantom Ranger; no new numeric tuning. Balance and legacy/playable generator/runtime synchronization pending.

Effective Phantom Ranger level-25 choices: Bow Mastery / Critical Power / Light Armor Mastery. Legacy generated row remains historical until playable generator sync.


### Decision 269 — Adventurer Dagger Mastery (owner approved, option A)
Add Dagger Mastery (209) as level-35 Adventurer (93) talent by reusing the approved Abyss Walker specialization in 208: add 100% of the natural flat dagger P.Atk contribution, preserve weapon predicate and actual source rank progression, no whole-stat or Blow/Lethal probability multiplier. Adventurer level-35 choices are Skill Mastery, Acrobatic Move and Dagger Mastery. Natural Wisdom, other natural passives and prior Focus Chance specialization remain unchanged. This completes the reviewed level-35 talent set, not the ongoing Rogue controls/balance/playable generator/runtime review.

Effective Adventurer level-35 talent set: Skill Mastery / Acrobatic Move / Dagger Mastery. Legacy generated row remains historical until generator sync.


### Decision 270 — Ghost Hunter Assassination (owner approved, option A)
Add Assassination (432) as level-35 Ghost Hunter (108) talent. Specialize only its natural Blow success contribution by adding 100% of that contribution, preserving applicable skill/weapon predicates, probability bounds and natural rank eligibility. Do not double the whole probability, grant guaranteed Blow success, amplify Lethal probability, change range or increase its natural dagger P.Atk contribution. Dagger Mastery and Critical Power remain distinct tier-25 choices. Ghost Hunter level-35 choices are Skill Mastery, Acrobatic Move and Assassination. Natural Wisdom unchanged; exact formula and balance validation, legacy generator and runtime sync pending.

Effective Ghost Hunter level-35 talent set: Skill Mastery / Acrobatic Move / Assassination (Blow success only). Legacy generated row remains historical until generator sync.


### Decision 271 — Ghost Sentinel Shadow Sense talent rejected (owner approved option B)
Do not select Shadow Sense (294) for Ghost Sentinel (109) at level 35. Preserve the natural Shadow Sense passive approved in 204/205 (+3 Accuracy during stealth and for three seconds after exit); no additional stealth capability or change to natural effect. Keep Skill Mastery and Acrobatic Move as the two approved level-35 choices, leaving the third vacancy open. Investigate another distinct specialization under 234 and the global prohibition on talent range amplification in 267. No playable grant or balance tuning authorized.

Effective Ghost Sentinel level-35 talent set: Skill Mastery / Acrobatic Move / unresolved vacancy. Legacy Wisdom talent excluded, natural Wisdom and Shadow Sense unchanged. No generator sync yet.


### Decision 272 — Ghost Sentinel Fatal Counter Mastery (owner approved revised option A)
Add authored selectable Fatal Counter Mastery (`talent:fatal-counter-mastery`, linked to existing Fatal Counter 314 on Hold W) only at Ghost Sentinel (109) level 35. Multiply the existing missing-HP damage bonus component by 1.50; base damage unchanged. Evaluate caster HP at release, preserve any-HP usability, bow predicate, MP cost, absence of HP cost, independent cooldown, range, other skills, and existing lethal eligibility. Do not multiply total final damage, confer an extra action, duplicate Bow Mastery or amplify range. The MP reduction proposal is superseded. Skill Mastery, Acrobatic Move and Fatal Counter Mastery are the final reviewed tier-35 options. Natural Wisdom and Shadow Sense remain unchanged. Actual curve, damage ordering and playtest balance, playable generator and runtime integration pending.

Effective Ghost Sentinel level-35 talent set: Skill Mastery / Acrobatic Move / Fatal Counter Mastery. Legacy generated row remains historical until generator sync.


### Decision 273 — Hawkeye/Sagittarius Snipe without extra range (owner approved option A)
Keep Snipe (313) as a level-25 selectable active talent for Hawkeye (9), inherited by Sagittarius (92), on Hold D. Remove only the +300 basic attack range effect; additional attack and skill cast range are both zero. Preserve natural archer range including Long Shot and Archery. Keep previously approved P.Atk, Accuracy and Critical Rate effects, bow requirement, MP cost and rank progression, 2s cast, 15s duration, 60s cooldown, independent cooldown from Rapid Shot, mandatory immobility, permitted attacks/skills and no voluntary cancellation. Supersede only the range portion of decisions 143 and 189; apply global rule 267 without an exception. Source evidence retained unchanged. No alternative talent or additional action approved; balance and playable generator/runtime integration pending.

Effective Snipe talent: level 25 / Hold D / stationary offensive self-buff / zero additional range. Legacy generated rows remain historical until generator sync.


### Decision 274 — Dedicated review of class ultimates (owner approved revised option C)
Distinguish early ordinary defensive skills from late class-defining ultimate abilities. Retain existing Human Vengeance (368) provisionally and defer final design and tuning to a dedicated review of every class's ultimate, including advanced defensive variants such as Sonic Barrier (442). Hell Knight (91) uses Vengeance on R, while Phoenix Knight (90) uses it on D and has a separate R; review those contexts individually rather than assuming both are ultimates. Assess class identity, availability, bindings, effects, duration, cooldown, counterplay, internal synergies and cross-class balance. Preserve global UD/UE exclusions (230) and the explicit Shillien Templar Vengeance exclusion (252); no new skills, reinstatements, numeric tuning or slot changes approved. Ultimate Escape source identity remains unverified. Existing ultimate designs are provisional until the dedicated review; do not mark fighter design or runtime complete.


### Decision 275 — Shared Accuracy and Human Rogue auxiliary inputs (owner approved option A)
Reserve auxiliary 1 for Accuracy (256) wherever eligible, including the reviewed Rogue lineage. In the Human dagger branch Treasure Hunter (8)/Adventurer (93), move selected Focus Chance (356) from auxiliary 1 to 3. In Hawkeye (9)/Sagittarius (92), move selected Hawk Eye (131) from auxiliary 1 to 3. Supersede only the input assignments of 191/192; preserve their existing selected talent gates, effects, timing, MP costs, weapon predicates and talent exclusivity. No new availability, effect stacking rule, passive conversion, talent allocation or dynamic slot compaction approved. Accuracy unlock/eligibility migration and Vicious Stance conflicts remain separate; other class paths unchanged. Human Rogue auxiliary 1 conflict groups resolved; generator/runtime pending.

Effective Human Rogue auxiliary bindings: Accuracy 1 when eligible; selected Focus Chance or Hawk Eye 3 in their respective branches. Do not compact unavailable slots.


### Decision 276 — Assassin auxiliary inputs (owner approved option A)
For Assassin (35) and its descendants (36,37,108,109), reserve Accuracy (256) auxiliary 1 and Vicious Stance (312) auxiliary 2 when eligible; move inherited Attack Aura (77) to auxiliary 3 at Assassin promotion, preserving Defense Aura (91) auxiliary 4. This explicit class override supersedes the Attack Aura auxiliary-2 assignment only for the Assassin lineage; Dark Fighter starter and other paths retain their approved bindings. Preserve effects, costs, talent/skill eligibility, natural aura acquisition and no dynamic compaction. No new skills or unlocks authorized by this input decision. All three auxiliary conflict groups resolved; main-bar conflict remains. Generator/runtime pending.

Effective Assassin auxiliary order: 1 Accuracy, 2 Vicious Stance, 3 Attack Aura, 4 Defense Aura; eligibility gates unchanged. Other Dark Fighter paths unchanged.


### Decision 277 — Rogue and Assassin shared weapon attack inputs (owner approved option A)
At first profession, Rogue (7) and Assassin (35) retain Q tap Mortal Blow (16, dagger) and W tap Power Shot (56, bow); add Hold W Stunning Shot (101, bow) to both when eligible. Human Rogue alone receives Hold Q Bleed (96, dagger) under the explicit direction in 256. Do not infer Bleed for Assassin or Elf approval. Preserve source rank/acquisition and weapon predicates, independent tap/hold cooldown and MP costs (254). Existing E/D and higher-class specialized kits remain unchanged; no automatic inherited slot override or additional grant. Rapid Shot placement still pending. Generator and runtime integration pending.

Effective level-10 Q/W: Rogue Q Mortal Blow / Hold Q Bleed; W Power Shot / Hold W Stunning Shot. Assassin Q Mortal Blow; W Power Shot / Hold W Stunning Shot. E/D remain as previously approved. Generated legacy rows pending sync.


### Owner correction associated with decision 278 — Power Break global exclusion (binding owner direction)
Power Break (115) is excluded globally, across every class and race, overriding any historical active, hold, talent, inherited or combination reference. This extends the class-specific exclusion in decision 251; retain the source identity/effect evidence for provenance only. Remove the stale Assassin D binding; D is vacant pending decision 278 on Rapid Shot. Do not alter Hex, Phantom Cubic, Freezing Strike or other independently approved abilities, and do not infer an automatic replacement. No runtime integration yet.

Effective Assassin D no longer contains Power Break. Historical generated rows are retained for audit until generator sync; no Power Break in playable export.


### Decision 278 — First-profession Rapid Shot (owner approved revised option A)
Grant natural Rapid Shot (99), temporary bow-only attack-speed self-buff, on D tap in Human Rogue (7) and Assassin (35) when eligible. Hold D empty; Power Break is globally excluded by the binding owner correction associated with 278 and is not reinstated. Preserve source acquisition/rank predicates, current E skills (Dash and Freezing Strike), prior Q/W bindings (277), and existing specialized descendant layouts, including Hawkeye/Sagittarius D. Independent tap/hold rule remains binding. Numeric cast, duration, reuse and balance validation pending; no automatic extension to Elf or altered descendant grants. This resolves the final reviewed Rogue input conflict, not all skill availability or progression decisions. Generator/runtime pending.

Effective Rogue/Assassin level-10 D: Rapid Shot (bow only), no hold variant; previous Power Break historical entries superseded. Generated rows remain historical until sync.


### Decision 279 — Global level-15 Accuracy/Vicious Stance talent pair (owner approved revised option B, expanded scope)
Offer Accuracy (256) and Vicious Stance (312) as mutually exclusive selected talents at level 15, inherited by descendants, in every source-eligible playable lineage. Preserve respective auxiliary 1/2 inputs, existing effects, MP activation/upkeep, natural weapon and acquisition predicates, and one choice per tier. Neither becomes naturally available, nor may either repeat as a later talent in the same ancestry. Verified source eligibility: Warrior (1), Rogue (7), Elven Scout (22), Assassin (35), Orc Raider (45) and their descendants (23 class IDs total). Only Warrior/Rogue/Assassin currently reviewed; Elf/Orc full tree design and availability mapping still require review. Do not grant elsewhere automatically. This supersedes level-25 Vicious Stance offers in Gladiator, Treasure Hunter and Hawkeye after individual replacement review; Warrior Accuracy remains level 15. Review which existing talent to retain in Rogue, Assassin and Warrior, then replace the three vacated tier-25 offers. Eight existing choices affected across six reviewed tiers; no specific retirement or replacement chosen yet. Prior offers preserved as historical inputs until reviewed migration; no playable export or runtime change.

Planned effective level-15 pair: Accuracy / Vicious Stance / one individually reviewed remaining choice. Later Vicious Stance vacancies pending; generated rows remain historical until migration.


### Decision 280 — Shared talent definitions and passive conversions (owner approved with balance amendment)
Define shared talent identity, effect, offered tier and eligibility once; class trees reference the canonical definition, with explicit unique exceptions only. Convert Accuracy (256), Vicious Stance (312), Holy Armor (197), Guard Stance (288) and Shield Fortress (322) to zero-MP passives with no manual input. Preserve selected talent gates for Accuracy/Vicious Stance (global mutually exclusive level-15 plan 279) and Holy Armor; preserve natural acquisition and equipment predicates for Guard Stance and its Shield Fortress evolution. The latter is one evolving passive, not two stacking grants. Remove activation and recurring MP costs, manual toggling and action slots; preserve unrelated abilities and no dynamic compaction. Riposte Stance (340) and Focus Attack (317) are deliberately unchanged because their tactical modes are distinct. Timed active buffs and shot-resource controls remain unchanged. Owner requires significant individual nerfs before conversion values can be exported; every old magnitude is historical baseline only, not approved passive strength. No automatic extra passive specialization multiplier. Review all five magnitudes case by case, then resume shared tier migrations. Unreviewed future trees still require operation-type audit and design review. No runtime or playable grant yet.

Effective operation policy: five converted passives have no action slots and zero MP; numeric tuning and level-15 talent replacements incomplete. Legacy generated rows and historic toggle descriptions are not playable authority.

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

## Elven Fighter

Decisions 296–297 cover all eleven classes and their kit coverage. Use the [Elven Fighter progression and controls](../../docs/design/elven-fighter.md) and [structured overlay](../../Shared/elven-fighter-design.json) for current kits, talents, songs and equipment eligibility.
