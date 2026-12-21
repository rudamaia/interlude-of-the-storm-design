# Self-buff policy — current design and historical rationale

For current magnitudes, operation types, class/talent gates and approval provenance, read the [current approval audit](self-buff-approval-audit.md) and [owning policy](../../Shared/self-buff-policy.json). Exact interactions are defined in `rules/suppressionPairPolicy`; a shared family or affected stat does not establish suppression. Later Archer conversions are scoped in `Shared/archer-design.json`. Source-only proposals remain unapproved.

The original decision-292 explanation below is retained as historical evidence. Its generic reductions, provider exclusions, counts and some active/passive descriptions were superseded. It is not a current specification.

<details>
<summary>Historical delegated decision-292 policy — superseded in the scopes described below</summary>

## Original decision-292 rationale

A generic self-only buff with an equivalent support buff becomes a weaker automatic fallback.
It consumes no MP and has no action binding. When an active allied/provider buff successfully
applies a positive modifier in the same family, the fallback contribution is suppressed.
It automatically resumes when the last such modifier disappears. Learning, selected talent,
rank, weapon predicates and genuine native masteries are preserved.

| Skill | Former bonus | Fallback bonus | Example active suppressor |
|---|---|---|---|
| Attack Aura | +8 / +12% P.Atk | +4 / +6% | Might |
| Defense Aura | +8 / +12% P.Def | +4 / +6% | Shield |
| War Cry | +20 / +25% P.Atk | +5 / +7% | Might |
| Rapid Shot | +8 / +12% bow attack speed | +4 / +6% | Haste |
| Reflect Damage (selected talent) | 10 / 15 / 20% | 5 / 7.5 / 10% eligible melee basics | Chant of Revenge |
| Accuracy (selected talent) | +2 (decision 284) | unchanged | Guidance |
| Vicious Stance (selected talent) | 60% of old flat critical damage per rank | unchanged | Death Whisper |
| Holy Armor (selected talent) | 5 / 8% Dark resistance | unchanged | Unholy Resistance |

These are design baselines, not measured live-match values. The canonical policy enumerates
all qualifying providers, including songs, dances, chants and positive components of composite
buffs. Only the strongest eligible fallback per family wins; no fallback stacks with an active
provider. Active-provider stacking rules are unchanged. A failed cast does not suppress anything.
A permanent passive talent remains selected even while its effect is suppressed.

**Distinct abilities remain distinct:** tactical bursts, tradeoffs, conditional modes and class
identity effects (Dash, Majesty, Thrill Fight, Snipe, Riposte Stance, Focus Attack) are not
generic fallback buffs. Guard Stance and Shield Fortress remain the existing unique defensive
passive evolution. Targetable/party buffs remain active. No new skill is granted merely because
it appeared in the source tree.

**Reviewed exceptions:** Gladiator Lionheart becomes a selected-only unique E action because
War Cry is no longer activated; Duelist retains the existing Riposte trigger and intrinsic
Master of Combat, without the duplicated War Cry adaptation. Rapid Shot has no binding; selected
Snipe keeps Hold D. Dark Fighter and dancer descendants retain both aura fallbacks without inputs,
and the active dance groups are unchanged.

The source audit covers 602 skill identities, 89 self/non-passive or targetable buff candidates:
5 reviewed conversions, 3 previously converted passives now also suppressed, 12 source-only
fallbacks, 63 retained distinct abilities, 3 exclusions, 3 targetable/non-self-only abilities.
Source-only fallbacks have proposed magnitude policies, not approved playable acquisition.
Future support-class reviews must tune the actual delivered buffs against these families.

</details>


## Decision 303 supersedes blanket policy above
Decision 303 owner correction: Rapid Shot (99) retains original +8%/+12% bow attack speed and stacks with Haste (1086). Previous 4%/6% and Haste suppression were delegated #292 assumptions, not individually owner approved. Confirmed exact nonstack pairs: Attack Aura (77)/Might (1068), Defense Aura (91)/Shield (1040). Do not infer nonstack from sharing a stat. Other delegated #292 reductions and suppression pairs require provenance review, and are not ratified here. No Unity runtime changes. The older table and statements above are historical and were over-broad; Rapid Shot's current values are the original +8%/+12%, never 4%/6%. Source IDs matter for exclusions, not merely matching buff families.


## Post-303 audit — restoration of earlier explicit owner approvals (not a new owner decision)

Delegated decision #292 was applied too broadly; these changes restore earlier individually approved owner designs and source values without requiring a new balance approval. War Cry (78) is a 60-second/180-second active +20/+25% P.Atk power window, on Warrior/Gladiator E per owner decision 24; Gladiator's selected Lionheart (287) is triggered by War Cry, not a second E action. The Duelist's separate Master of Combat adaptation (owner decision 14) remains authoritative; Warlord/Dreadnought Battle Roar remains unchanged. Reflect Damage (86) is a selected active buff on Dark Avenger/Hell Knight auxiliary 1 per decision 190: original 10/15/20% eligible melee-basic reflection, 60s duration, 90s cooldown, source activation MP preserved, not a permanent fallback. Attack Aura (77) and Defense Aura (91) restore original +8/+12% stat multipliers under owner decisions 202/203; passive input simplification retains the two owner-confirmed nonstack interactions with Might (1068) and Shield (1040) respectively. Rapid Shot (99) retains original +8/+12% and stacks with Haste under #303. All other #292 source-only or individually unconfirmed fallbacks remain unresolved; their numeric effects were not changed here. Pinned source: `Reference/interlude-c6/skills/0000-0099.json`. This concerns design records/wiki, not Unity runtime.

The earlier table on this page is historical #292 delegated tuning; current canonical magnitudes are: Attack Aura 8/12%, Defense Aura 8/12%, Rapid Shot 8/12%. War Cry and Reflect Damage are **active**, not fallback passives. The suppression resolver is pair-specific and does not infer stacking from a shared modified attribute. For selected-talent activation of Reflect Damage, the skill is only usable after the existing talent selection has been made.
