# Post-303 review of delegated self-buff policy (#292)

**Provenance boundary:** original C6 skill XML and source acquisition establish what the original game did, **not** an automatic MOBA skill grant. Direct owner decisions, explicit numeric approvals and class/talent gates take precedence over blanket delegated #292 rules. The Wiki and registry are design evidence, not runtime implementation.

## Results and authority

| Source ID | Skill | Canonical disposition | Evidence |
|---:|---|---|---|
| 77 | Attack Aura | 8% / 12% P.Atk; natural self-buff converted to passive. Only explicit Might 1068 exclusion. | Owner #202 and #303 correction; pinned C6 |
| 91 | Defense Aura | 8% / 12% P.Def; passive. Only explicit Shield 1040 exclusion. | Owner #203 and #303 correction; pinned C6 |
| 99 | Rapid Shot | 8% / 12% bow attack speed passive, **stacks with Haste**. | Owner #303; pinned C6 XML |
| 78 | War Cry | Original +20% / +25% P.Atk, **active** 60s/180s on Warrior and Gladiator. Gladiator's selected Lionheart is triggered by War Cry; Duelist Master of Combat inherits its own preapproved treatment. | Owner #24, #14; original C6 XML |
| 86 | Reflect Damage | **Selected active**, 10% / 15% / 20% melee-basic reflect, 60s/90s on Dark Avenger / Hell Knight auxiliary 1. | Owner #190; original C6 XML |
| 256 | Accuracy | Selected passive, approved +2 Accuracy; source +3 is deliberately adjusted. **No specific provider-suppression pair approved**. | Owner #280–281, #284 |
| 312 | Vicious Stance | Selected passive, 60% of source critical damage by rank; specific numerical approval. **No provider-suppression pair approved**. | Owner #280, #282, #284 |
| 197 | Holy Armor | Selected passive, approved Dark resistance 5%/8%, distinct from original 7%/10%; **no provider-suppression pair approved**. | Owner #280, #283–284 |
| 415 | Spirit of Sagittarius | Natural passive, original 10%/20%/30% MP skill cost reduction with source eligibility on the three Archer branches. | Owner #300; `Shared/archer-design.json` |
| 416 | Blessing of Sagittarius | Natural passive, original 10%/20%/30% physical skill reuse reduction, **only Hawkeye/Silver Ranger and descendants**. | Owner #301; `Shared/archer-design.json` |

The source-only #292 fallback candidates **72 Iron Will, 196 Holy Blade, 422 Polearm Accuracy, 423 Infernal Form, 424 War Frenzy, 1001 Soul Cry, 1047 Mana Regeneration, 1283 Soul Guard** retain their legacy draft reduction records **only for audit**. None was automatically granted or numerically approved by the owner. Future design must assess the original operation, duration, reuse, recurring cost, rank eligibility and native XML stacking individually. Do not treat any old proposed reduction as authorized.

## Stacking: compare effects and source groups, not only stats

Source skill attribute `pAtkSpd` alone does **not** imply shared `stackType`. Rapid Shot does not declare Haste's `pAtkSpeedUp` group and may coexist with Haste (#303). The confirmed pairs are **Attack Aura 77 / Might 1068**, **Defense Aura 91 / Shield 1040**, **Sprint 230 / Wind Walk 1204**, and **Spirit Barrier 123 / Magic Barrier 1036**. An active provider's family, party source or positive numeric contribution does not independently authorize suppressing a passive. The source-aware design resolver has no Unity runtime authority.

Separate passive conversion from magnitude and stacking: a continuously renewable buff can lose its button without losing strength; timed burst effects (War Cry), tactical tradeoffs, resource transfers and mana-upkeep toggles are different decisions.

## Repository invariant

`Shared/self-buff-policy.json` retains historical #292 `sourceInventory` categories for traceability. `source_policy_only` entries are ungranted, even if the same skill gained an explicit later owner-approved conversion in a separate canonical Archer record. For 415 and 416, only `historical292ProposalPercent` contains superseded reductions; `magnitude.ranks` now reports the approved original 10/20/30 values. Keep owner-approved rank mappings separate from source L2 acquisition milestones and runtime calculations.

### Remaining work

- Verify original native stack groups for any *new* overlapping active/passive skills rather than declaring shared family suppression.
- Review each of the remaining eight source-only numeric proposals with user approval before adding it as playable design.
- Verify exact stacking and modifier math in Unity separately; **no Unity files were modified** during this audit.

Decisions 309 and 312 restore Sprint (+20/+33) and Spirit Barrier (+15/+23/+30%) as natural passives for their original Elf lineages. Exact confirmed provider pairs are Sprint/Wind Walk and Spirit Barrier/Magic Barrier. Decision 317 converts Fortitude to scoped natural 15% stun/paralysis resistance on four third-job tanks only; no Orc grant.
