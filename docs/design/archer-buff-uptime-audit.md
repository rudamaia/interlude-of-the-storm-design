# Archer sustained-uptime review — after Decision 301

Status: **source-verified review; no new owner-approved gameplay decision**.

## Conversion criterion
When original duration / recast permits effectively continuous, intentional self-buff uptime, and no tactical activation choice needs to remain, conversion to a natural zero-input passive can be a pure quality-of-life change. Preserve original source rank gates and original effect magnitudes. A shorter buff duration than reuse, an activation trade-off or meaningful timing counterplay makes the active mechanically distinct; **do not convert it automatically**. The criterion does not generalize to HP/MP exchange skills (e.g. Pain of Sagittarius), whose per-use resource transfer is an active tactical decision, even if reusable frequently. A natural passive must not replace ongoing costs or consumable effects without explicit review.

## Pinned C6 reference
Source: `Reference/interlude-c6/skills/0400-0499.json` (original pinned server XML at `f3d3b329657c0f031dab107e6d4ceb5ddad0bea6`). Source properties are evidence, not match-level balance approvals.

| ID | Skill | Original duration | Reuse | Maximum nominal uptime | Original tactical properties | Assessment |
|---|---|---:|---:|---:|---|---|
| 413 | Rapid Fire | 120s | 180s | 66.7% | Bow only. +flat P.Atk (62–100 by rank), ×1.20 bow attack speed, −300 bow range. | **Keep active:** 60s unavoidable downtime and range trade-off; no passive conversion. |
| 414 | Dead Eye | 120s | 180s | 66.7% | Bow only. +flat P.Atk (124–199), +1–3 Accuracy, ×1.15–1.20 critical damage, ×0.80 bow attack speed. | **Keep active:** 60s unavoidable downtime and attack-speed trade-off; no passive conversion. |
| 415 | Spirit of Sagittarius | 1200s | 180s | 100% | Physical skill MP use ×0.9/0.8/0.7. | Already approved passive under #300. |
| 416 | Blessing of Sagittarius | 1200s | 6s | 100% | Physical reuse ×0.9/0.8/0.7. | Already approved passive under #301; source eligibility 9/24 and descendants 92/102 only. |
| 417 | Pain of Sagittarius | instantaneous | 20s | Not an uptime buff | Sacrifices HP to regenerate MP per cast. | **Keep active:** intentional resource trade-off. |

Original nominal uptime is a theoretical scheduling ceiling assuming the effect can be immediately refreshed when reuse permits; it does not constitute a MOBA-specific cooldown rebalance. Actual timing should be validated independently.

## Next design questions
Confirm the placement and input usability of Rapid Fire/Dead Eye in the specific reviewed Archer kits without displacing approved actions. Review whether other short-lived class buffs genuinely have sustainable 100% uptime, checking duration, reuse, cast cost, effect target and original source acquisition before any conversion. Preserve already approved decisions and separate source evidence from playable grants.

## Additional 100%-uptime Archer sources and existing approvals

| ID | Skill | Original duration / reuse | Source effect | Current decision-specific result |
|---|---|---|---|---|
| 99 | Rapid Shot | 1200s / 10s | Bow attack speed ×1.08/×1.12 | **Already** converted to the weaker natural fallback under owner decision 292; canonical `Shared/self-buff-policy.json#fallbacks.99` and `Shared/rogue-design.json#approvedRapidShot`. Do not silently restore full original strength or an active button. |
| 131 | Hawk Eye | 300s / 10s | Accuracy +6/+8/+10, P.Def ×0.90 | Nominal uptime 100%, but activating is also an explicit defensive trade-off. It remains a selected active Hawkeye/Sagittarius option under existing design. **Potential decision for later review:** permanent always-on benefit and defense penalty would remove the user's ability to switch the trade-off off; consider retaining active vs intentionally making both always-on, without presuming approval. |

The uptime criterion is **necessary, not sufficient**, when original temporary buffs carry tactical opt-out, original resource exchanges or approved talent gates. Original source data: `Reference/interlude-c6/skills/0000-0099.json` and `0100-0199.json`. No new approval inferred here.


## Decision 303 supersedes older Rapid Shot audit assertion
Decision 303 owner correction: Rapid Shot (99) retains original +8%/+12% bow attack speed and stacks with Haste (1086). Previous 4%/6% and Haste suppression were delegated #292 assumptions, not individually owner approved. Confirmed exact nonstack pairs: Attack Aura (77)/Might (1068), Defense Aura (91)/Shield (1040). Do not infer nonstack from sharing a stat. Other delegated #292 reductions and suppression pairs require provenance review, and are not ratified here. No Unity runtime changes. Rapid Shot still requires Bow and its original source rank acquisition. Haste no longer suppresses it in canonical policy. The earlier weakened-fallback entry was not owner-approved.
