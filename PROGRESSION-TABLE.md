# Full progression matrix
Working levels and grades; TBD means not yet decided, not an omission to fill by guessing.
| Level | Grade | Class / parent | Active kit | Automatic passives (in addition to Relax) | Talent milestone / choices | Equipment |
|---|---|---|---|---|---|---|
|1|NG|Human Fighter|Power Strike / Mortal Blow / Power Shot, weapon gated|Weapon Mastery, Armor Mastery|5: Boost Attack Speed / Boost HP / Boost Evasion|1h sword, 1h blunt, 2h sword, polearm, dagger, bow; Wooden/Bronze; compatible shield|
|10|D|Warrior / HF|Q Power Smash/Wild Sweep; W Stun Attack; E War Cry; D Battle Roar|Sword/Blunt, Polearm, Light/Heavy mastery|15 Boost HP / Fast HP Recovery / Accuracy|D weapon/armor choices TBD|
|10|D|Knight / HF|Q Hate, W Shield Stun, E Guard Stance (collective aura), D empty|Heavy, Shield mastery|15 Shield Mastery / Focus Mind / Deflect Arrow|TBD|
|10|D|Rogue / HF|Q Mortal Blow (dagger); W Power Shot (bow); E Dash; D empty|Dagger/Bow/Light Armor Mastery|15 Boost Evasion / Critical Chance / Quick Step|D weapon/armor catalog TBD|
|20|C|Gladiator / Warrior|Q contextual Triple Slash/Double Sonic Slash/Triple Sonic Slash; W Sonic Blaster; E War Cry; D Sonic Focus|Dual Weapon, Light/Heavy mastery, Final Frenzy|25 Sonic Move / Vicious Stance / Lionheart|Dual swords; light/heavy|
|20|C|Warlord / Warrior|Whirlwind, Thunder Storm, Provoke, Battle Roar|Polearm, matching armor mastery, Final Frenzy|25 Thrill Fight / Lionheart / Polearm Mastery|Polearm; armor details TBD|
|20|C|Paladin / Knight|Hate, Shield Stun, Holy Blessing/Sacrifice, Ultimate Defense|Heavy, Shield mastery; Final Fortress|25 Majesty / Holy Armor / Sanctuary|Exact weapon/set TBD|
|20|C|Dark Avenger / Knight|Hate, Shield Stun, Drain Health, Summon Dark Panther|Heavy, Shield mastery, Final Fortress|25 Reflect Damage / Judgment / Lionheart|Exact weapon/set TBD|
|20|C|Treasure Hunter / Rogue|Deadly Blow, Backstab, Dash, Trick|Dagger, Light mastery, Boost Evasion, Boost Attack Speed, Critical Chance, Critical Power, Quick Step|25 Esprit / Focus Chance / Vicious Stance|Dagger; light/heavy|
|20|C|Hawkeye / Rogue|Power Shot, Stunning Shot, Double Shot, Rapid Shot (hold D: Snipe if talented)|Bow, Light mastery, Boost Evasion, Critical Chance, Quick Step, Long Shot|25 Snipe / Vicious Stance / Hawk Eye|Bow; light/heavy|
|30|B|Duelist / Gladiator|Q contextual slashes; W Sonic Blaster; E Riposte Stance; D Rage/Focus; R Sonic Barrier|Inherited + Master of Combat (War Cry absorbed)|35 Skill Mastery / Wisdom / Health|Dual swords; light/heavy|
|30|B|Dreadnought / Warlord|Q Whirlwind; W Shock Blast; E Provoke; D Battle Roar; R Earthquake|Inherited + Master of Combat|35 Skill Mastery / Wisdom / Health|Polearm; armor details TBD|
|30|B|Phoenix Knight / Paladin|Q Hate; W Shield Stun/Shield Slam; E Holy Blessing/Touch of Life; D Vengeance; R Soul of the Phoenix|Inherited + Knighthood|35 Wisdom / Health / Shield Mastery (extra rank)|1h compatible weapon + shield; heavy|
|30|B|Hell Knight / Dark Avenger|Q Hate; W Shield Stun/Shield Slam; E Touch of Death; D Summon Dark Panther; R Vengeance|Inherited + Knighthood|35 Wisdom / Health / Magic Resistance|1h compatible weapon + shield; heavy|
|30|B|Adventurer / Treasure Hunter|Q Lethal Blow; W Backstab; E Dash; D Bluff; R Mirage|Inherited + Assassination|35 Skill Mastery / Wisdom / Acrobatic Move|Dagger; light/heavy|
|30|B|Sagittarius / Hawkeye|Q Power Shot; W Stunning Shot/Hamstring Shot; E Lethal Shot; D Rapid Shot (hold: Snipe if talented); R Symbol of the Sniper|Inherited + Archery|35 Skill Mastery / Wisdom / Esprit|Bow; light/heavy|
|35|A|All third jobs|No new slot|Inherited|Choose one of the three class-specific talents above|A grade choices TBD|
|40|S|All third jobs|No new slot specified|Inherited; no new passive specified|No new talent confirmed|S grade choices TBD|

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

C Grade level 20: owner approved five armor sets: Composite and Full Plate heavy; Plated Leather, Drake Leather and Theca Leather light. Preserve distinct original set bonuses and conditional shield bonuses where applicable, excluding helmets. Proposed weapon catalog: Samurai Longsword, Yaksa Mace, Berserker Blade, Orcish Poleaxe, Crystal Dagger, Eminence Bow, Katana x Katana dual swords; proposed shields Composite Shield and Full Plate Shield. Exact retail item identities, stats, set bonuses, component pieces and assets remain to be validated; weapon/shield selection not separately approved.

B Grade level 30: owner approved eight armor sets: Blue Wolf, Doom, Zubei and Avadon, each Heavy and Light. Proposed weapons: Damascus, Deadman's Glory, Guardian Sword, Lance, Demon's Dagger, Bow of Peril, Samurai Longsword x Samurai Longsword.

A Grade level 35: owner approved eight armor sets: Dark Crystal, Tallum, Nightmare and Majestic, each Heavy and Light. Proposed weapons: Dark Legion's Edge, Barakiel's Axe, Sword of Ipos, Tiphon's Spear, Naga Storm, Shyeed's Bow; dual swords pending correction. Proposed shields Dark Crystal Shield and Nightmare Shield.

S Grade level 40: owner approved Forgotten Blade, Basalt Battlehammer, Heaven's Divider, Saint Spear, Angel Slayer, Draconic Bow, Tallum Blade x Dark Legion's Edge, Imperial Crusader Shield, Imperial Crusader Heavy and Draconic Leather Light. Tallum Blade x Dark Legion's Edge is S, not A. All 27 armor sets approved. Original item identities, stats, exact components, shield bonuses and assets require verification; C/B/A weapons and shields remain candidates. Numerical MOBA balance deferred.

Owner directive: equipment grade unlock does not force replacement or interrupt gameplay. Until a player chooses equipment, retain current equipment, stats, set bonuses and visuals. Confirmed armor selection replaces the entire visual and statistical set atomically. Players may configure progression templates before the match or choose equipment in real time. Preconfigured choices apply at the relevant milestone; manual choices remain pending without interrupting gameplay. No shop or base visit required. Owner waived further item catalog revalidation as a design-stage gate; implementation asset mapping and numeric balance remain separate. Previously approved global mechanics need not be reopened. Hybrid template/manual overrides and skipped-grade behavior remain open.

Owner approved skipping equipment grades: when a higher grade is unlocked, players may select that grade directly without completing pending intermediate grade choices. Superseded intermediate choices are discarded without penalty. Current equipment remains active until replacement is confirmed.

Owner approved hybrid progression templates: each grade independently supports automatic preconfigured or manual weapon configuration and armor set selection. Pending manual choices do not block automatic progression of other equipment categories. Existing equipment remains active until its own replacement is confirmed or automatically applied. Skipped-grade rules apply independently per equipment category.

Owner approved editing future, unapplied template choices during a match, including switching between automatic and manual selection. Applied equipment choices remain locked until the next grade. Equipment progression conceptual design is complete.

Owner approved Heroes of the Storm-style team-wide shared XP: one XP pool and level per team, independent opposing team progression. Each eligible XP event is credited once, not multiplied by nearby allies. All team members unlock class, talent and equipment milestones simultaneously, with individual choices and existing nonblocking equipment rules preserved. XP collection eligibility, minion soak mechanics, sources, catch-up and numerical XP curve remain open; HotS-style shared XP does not automatically approve every HotS collection rule.

<!-- DARK-FIGHTER:BEGIN -->

## Dark Fighter

The equipment column shows legal configurations for each transfer. See the [equipment catalog](DarkFighter/GEAR.md) for the named gear and its Interlude IDs.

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

See the [Dark Fighter rules](DARK-FIGHTER.md) for stance, targeting and talent effects. The [item matrix](DarkFighter/GEAR.md) lists each grade and shield option.

<!-- DARK-FIGHTER:END -->
