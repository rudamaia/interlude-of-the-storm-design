# Interlude of the Storm · Dark Fighter

The [rivalry opening](principles.md#rivalry-opening) uses the level 1 Dark Fighter for this branch. Transfers follow the normal progression.

**Current override #294:** Only Gladiator/Duelist can choose Light or Heavy. Former dual-permission classes are Light-only; existing Heavy-only tanks remain Heavy-only. See Shared/global-design-rules.json#rules.armorEligibility for the canonical current rule, including Dreadnought talent eligibility. Historical gear rows remain source evidence.

**Current override #292:** Attack Aura, Defense Aura and Rapid Shot use [shared fallback policy](self-buff-families.md). Earlier activation/slot/magnitude descriptions below are historical where they conflict.


This is the Dark Elf martial tree. The owner delegated the whole tree on 17 December 2026. Each choice below belongs to the game design. The linked Interlude tables establish skill availability and original roles. Match levels, slot assignments and adaptations belong to Interlude of the Storm.

**Current talent revision:** Assassin tier 15 shares Accuracy / Vicious Stance / Quick Step with Rogue. At tier 25 both Assassin branches offer Esprit instead of the duplicate critical-damage specialization; their weapon and armor mastery talents stay. See decisions 286/291 below.

## Pick a route

| Level 10 | Level 20 | Level 30 | What distinguishes the route |
|---|---|---|---|
| Palus Knight | Shillien Knight | Shillien Templar | Draw pressure, drain life and direct the fight with cubics and a shield. |
| Palus Knight | Bladedancer | Spectral Dancer | Fight with dual swords, choose a party dance and time area control. |
| Assassin | Abyss Walker | Ghost Hunter | Expose an enemy's back and punish melee retaliation. |
| Assassin | Phantom Ranger | Ghost Sentinel | Trade attack speed for power and use missing HP to threaten a countershot. |

Use the [Palus Knight kits](../../DarkFighter/PALUS-KNIGHT.md) or [Assassin kits](../../DarkFighter/ASSASSIN.md) for slot changes, inherited passives, talent effects and counterplay. The [equipment matrix](../../DarkFighter/GEAR.md) maps all six grades to client IDs. The [progression table](../../PROGRESSION-TABLE.md#dark-fighter) summarizes each kit.

## Level 1 · Dark Fighter (31)

Decision 305 confirms the starter bindings for the action identities approved in decision 239.

A weapon changes the opening attack. It never chooses the first job for you. A one-handed sword, blunt or greatsword gives **Q Power Strike (3)**. A dagger gives **Q Mortal Blow (16)**. A bow gives **Q Power Shot (56)**. A polearm relies on its multi-target basic and leaves Q empty. A shield is optional only with a one-handed sword or blunt.

Every setup has **W Drain Health (70)**, a targeted dark spell that restores HP to its caster from damage dealt. Resolve resistance first. No HP returns on a failed hit, against an immune target or from overkill damage. Cap the heal at missing HP. The shot toggle uses the magical channel once for the cast. The returned HP consumes no second charge. E, D and R start empty.

**Weapon Mastery (141)** and **Armor Mastery (142)** are automatic and give way to specialized masteries at transfer. Natural recovery applies to everyone. Relax is specific to the Human scaffold. Dark Fighter draws its early sustain from Drain Health. The three familiar weapon attacks and the extra spell are compressed from the [Dark Fighter Interlude tree](https://l2interlude.com/en/class/dark-fighter/) into the first match stage. No Assassin or Palus Knight action arrives before its transfer.

## Level 5 · Tattoo configuration

Decision 159 supersedes the former racial talent milestone. The player unlocks one ordinary Tattoo slot at level 5, with balanced +1/-1 potency and the eight eligible attribute-pair combinations under decisions 160–162. See decisions 163–168 for grade, selection, modification windows, templates and resource preservation.

Attack Aura (77), Defense Aura (91) and Shadow Sense (294) are no longer selectable talents or inherited selected bonuses. Retain their original source records: the two auras are timed active self-buffs, not natural passives; Shadow Sense is a natural conditional passive acquired at effective L2 level 15 in the Dark Fighter tree. Its prior brush adaptation must be reviewed separately as a natural passive, not implicitly granted as a replacement talent. No new effect or magnitude approved here.

## Progression contract

- At team levels 10, 20 and 30, select a direct child of the active class. Even after an XP jump, resolve ancestry in order. A class choice and any mandatory gear replacement take effect together. Until then, the previous kit remains usable. Never grant a later class ability on the strength of a build template alone.
- At 15, 25 and 35, choose one of three talents belonging to the class at that stage. Level 5 is the independent Tattoo milestone; it grants no class talent. An unspent choice survives later transfers and stays attached to its original choices. A selected extra rank is independent of an automatic rank. Equipment-specific bonuses apply only with matching gear. The job records list the effective automatic passives after replacement.
- Only the third job gets R. Holds use the named key and are resolved once per press. A hold never fires its tap first. Keep target eligibility, immunity groups, taunt replacement, target lockout, the shared shot pool and CP-free lethal rules from [the global decisions](../history/decisions.md). Team level governs unlocks, while each player chooses their own class, gear and talents.
- A grade unlock never strips existing equipment. Level 35 brings A grade and the last talent. Level 40 brings S grade without another talent or skill slot. No shop, helmet, CP resource or invented class skill is required.

## Data and verification

[Class records](../../DarkFighter/classes.json) use the local Mobius CT0 identifiers. [Equipment rows](../../fighter-gear.tsv) reference the Interlude client. [Short skill descriptions](../../DarkFighter/skills.tsv) describe the match version. The Unity checkout builds the catalog and summary with `python3 tools/build_fighters.py` and checks them with `--check`. Class membership and animation availability are separate checks. An animation record does not imply a unique effect prefab or a working combat implementation.


## HP/MP growth — decision 116
Owner approved C2 mapping MOBA 1/10/20/30/40 to Interlude 1/20/40/68/80, piecewise linear effective level. Normalize intermediate growth segments to meet the next class base anchor continuously, preserving source endpoints and no artificial promotion bonus. For a segment of length N, source base B, increment A and next base C, use M=2*(C-B-A*N)/(N*(N+1)); evaluate B+A*n+M*n*(n+1)/2. Keep final segment source coefficient. Third-job kit unlock at MOBA 30 does not move the original growth boundary at effective level 76. Apply racial CON/MEN multipliers separately; preserve resource percentages. No CP. See [HP-MP-GROWTH.md](../balance/hp-mp-growth.md). This is a MOBA adaptation, not verified retail data. Dark Fighter numeric validation and Unity integration remain pending.


Dark Fighter numeric baseline for decision 116 is now calculated and validated across all four on-time routes; see [HP-MP-GROWTH.md](../balance/hp-mp-growth.md) and [dark-fighter-hp-mp.csv](../../Reference/fighter/dark-fighter-hp-mp.csv). Delayed transfers, independent coefficient corroboration and Unity integration remain pending.


117. Owner approved delayed class transfer resource behavior: team level and natural HP/MP growth continue while the current class remains active. On transfer recalculate maxima for the selected class at current effective level and preserve current HP/MP percentages, without bonus healing, shot refill or cooldown reset. Implementation proposal (not separately owner-approved): extend the current normalized segment beyond its next growth anchor using its terminal derivative, rather than extrapolating quadratic acceleration; verify against all legal delayed-transfer routes before adoption. Shared ancestry segments have identical next base anchors in the current Fighter dataset. Decision 116 on-time tables remain unchanged. HP/MP growth design baseline complete for both Fighter races; independent coefficient corroboration and Unity implementation/tests remain outstanding. Regeneration and skill/equipment modifiers are separate balance work.


### Decision 154 — Owner revision (supersedes previous decision 154)
Remove globally skills designed exclusively for stationary/resting resource recovery, including Relax (226) and Vital Force (148). They grant no passive or active effects, consume no slots and are not converted to combat regeneration. Applies to all races and classes, including Human and Orc Fighter Relax and all Vital Force lineages. Rationale: Recall and base recovery replace MMORPG downtime; permanent combat regeneration would introduce an unintended racial/class advantage. Preserve natural regeneration, Fast HP Recovery, Focus Mind and Esprit (original running condition), and combat heals/drains. Supersedes all earlier Relax grants, rates and passive inheritance references and the previous decision 154; historical source values remain evidence only. No nerf coefficients approved. Structured records, generated matrices, reference calculator and Unity must be synchronized and tested before implementation is considered complete.


### Decision 155 — Non-applicable system passives (owner approved)
Globally exclude Acrobat (173), Boost Breath (195), Quiver of Holding (418), Lucky (194), Expertise (239), Create Common Item (1320), and Divine Inspiration (1405), because their original fall damage, underwater breathing, inventory, early penalties, grade penalties, crafting and buff-cap systems are not applicable to the MOBA. No substitute combat bonuses, talent grants or slots. Preserve source records as historical evidence. This supersedes the applicability review in decision 149 for these IDs. Does not exclude Acrobatic Move or other genuine combat passives. Synchronize structured records, generated matrices and Unity; implementation and tests remain pending.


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


### Decision 254 — Independent Tap/Hold cooldowns (global owner correction)
Tap and Hold share only a physical input slot, never a cooldown. Each distinct skill retains independent cooldown, MP cost, availability and execution checks. Default UI displays the primary (Tap) skill icon and its own radial opacity cooldown overlay. Holding switches display to the secondary skill icon and its own cooldown overlay; execute only if that skill is available, otherwise display its cooldown without execution. On release restore primary icon; both timers continue independently regardless of display. Supersedes all previous shared-slot cooldown statements globally, including Human and Dark Fighter lineages, without changing explicitly fused single skills or shared resource pools. Recalculate Life Leech talent balance without Freezing Strike cooldown contention. Structured/runtime synchronization and UI/input tests pending.


### Decision 267 — Global no talent range amplification and Sagittarius Archery (owner approved, revised option C)
Globally prohibit amplification of attack or skill cast range through talent specialization. Preserve natural range contributions and inherent source predicates; no artificial range compression. Archery (431) is approved as Sagittarius (92) level-35 talent with +100% of only the natural bow P.Atk contribution; preserve its natural range contribution unchanged. Retain Skill Mastery and Esprit. Long Shot (113) is natural only: retire the extra-range talent specialization previously approved for Phantom Ranger/Ghost Sentinel under decision 209; do not remove natural ranks or baseline archer range. Phantom Ranger level-25 replacement remains pending. Natural range preservation in decision 209 remains binding; only its amplified talent clause is superseded. Existing Snipe's intrinsic temporary range effect as a talent-unlocked active buff requires separate explicit review; no automatic rewrite. Balance and playable generator/runtime synchronization pending.


### Decision 268 — Phantom Ranger Critical Power (owner approved, option A)
Replace the retired level-25 Long Shot talent with Critical Power (193) in Phantom Ranger (37), retained by Ghost Sentinel (109). Reuse decision 211: add 100% of the natural flat physical basic-attack critical damage contribution, preserving actual eligible rank progression and predicates; no extra critical chance, Blow success, lethal probability or range. Pinned Assassin ancestry supports natural eligibility; recover the missing legacy passive reference during generator migration without granting earlier ranks. Bow Mastery and Light Armor Mastery remain the other level-25 choices. Natural Long Shot and natural range remain unchanged under 267. Shared effect definition applies to both Abyss Walker and Phantom Ranger; no new numeric tuning. Balance and legacy/playable generator/runtime synchronization pending.


### Decision 270 — Ghost Hunter Assassination (owner approved, option A)
Add Assassination (432) as level-35 Ghost Hunter (108) talent. Specialize only its natural Blow success contribution by adding 100% of that contribution, preserving applicable skill/weapon predicates, probability bounds and natural rank eligibility. Do not double the whole probability, grant guaranteed Blow success, amplify Lethal probability, change range or increase its natural dagger P.Atk contribution. Dagger Mastery and Critical Power remain distinct tier-25 choices. Ghost Hunter level-35 choices are Skill Mastery, Acrobatic Move and Assassination. Natural Wisdom unchanged; exact formula and balance validation, legacy generator and runtime sync pending.


### Decision 271 — Ghost Sentinel Shadow Sense talent rejected (owner approved option B)
Do not select Shadow Sense (294) for Ghost Sentinel (109) at level 35. Preserve the natural Shadow Sense passive approved in 204/205 (+3 Accuracy during stealth and for three seconds after exit); no additional stealth capability or change to natural effect. Keep Skill Mastery and Acrobatic Move as the two approved level-35 choices, leaving the third vacancy open. Investigate another distinct specialization under 234 and the global prohibition on talent range amplification in 267. No playable grant or balance tuning authorized.


### Decision 272 — Ghost Sentinel Fatal Counter Mastery (owner approved revised option A)
Add authored selectable Fatal Counter Mastery (`talent:fatal-counter-mastery`, linked to existing Fatal Counter 314 on Hold W) only at Ghost Sentinel (109) level 35. Multiply the existing missing-HP damage bonus component by 1.50; base damage unchanged. Evaluate caster HP at release, preserve any-HP usability, bow predicate, MP cost, absence of HP cost, independent cooldown, range, other skills, and existing lethal eligibility. Do not multiply total final damage, confer an extra action, duplicate Bow Mastery or amplify range. The MP reduction proposal is superseded. Skill Mastery, Acrobatic Move and Fatal Counter Mastery are the final reviewed tier-35 options. Natural Wisdom and Shadow Sense remain unchanged. Actual curve, damage ordering and playtest balance, playable generator and runtime integration pending.


### Decision 274 — Dedicated review of class ultimates (owner approved revised option C)
Distinguish early ordinary defensive skills from late class-defining ultimate abilities. Retain Vengeance (368) on all four original third-job tanks under decision 316, provisionally and defer final design and tuning to a dedicated review of every class's ultimate, including advanced defensive variants such as Sonic Barrier (442). Hell Knight (91) uses Vengeance on R, while Phoenix Knight (90) uses it on D and has a separate R; review those contexts individually rather than assuming both are ultimates. Assess class identity, availability, bindings, effects, duration, cooldown, counterplay, internal synergies and cross-class balance. Preserve global UD/UE exclusions (230); decision 316 supersedes the Shillien and Eva exclusions and approves their new bindings. No final ultimate numerical tuning approved. Ultimate Escape source identity remains unverified. Existing ultimate designs are provisional until the dedicated review; do not mark fighter design or runtime complete.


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


### Decision 281 — Accuracy passive balance (owner approved A)
Accuracy (256) grants +1 Accuracy, down from the historical +3 toggle (66.7% reduction), only when the shared level-15 talent is selected. No activation, recurring MP, action slot, extra multiplier or automatic natural grant. Canonical magnitude: Shared/global-design-rules.json#rules.passiveConversions.approvedMagnitudes.256. Applies once to every eligible lineage; tier replacements and runtime integration still pending. The reference hit model implies about +2 percentage points in its uncapped linear region; gameplay validation pending. Other four converted passives remain numerically unapproved.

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
