# Design continuation contract

This repository is the source of truth for design **only**, not Unity implementation. Read the latest [decisions](docs/history/decisions.md), [principles](docs/design/principles.md), [handoff](docs/maintenance/handoff.md), [Human Fighter](docs/design/human-fighter.md), [Dark Fighter](docs/design/dark-fighter.md), [progression](PROGRESSION-TABLE.md) and [balance backlog](docs/balance/backlog.md). User discussion may be in Portuguese. All repository-authored documentation, data labels, identifiers, descriptions, UI copy, issue templates and new decision records must be in English. Preserve original external source evidence and stable identifiers. Latest approved decisions supersede historical prose and legacy generator inputs. Never infer a playable grant from source eligibility, or infer approval from a candidate.

## Shared / Unique
Define skill identity, effect families, acquisition policy and talent definitions once in `Shared/`. Prefer inheritance and references; write only unique class overrides. Preserve source IDs and rank evidence. Decisions 280/292 are historical delegated baseline; owner correction #303 supersedes generic family suppression and Rapid Shot reduction. Preserve original Rapid Shot +8/+12% and stacking with Haste. Only exact Attack Aura/Might and Defense Aura/Shield nonstack pairs are confirmed. Never infer a nerf or buff-slot exclusion from equal affected stats. Review source evidence before claiming equivalence. Update decision history, affected records, balance backlog and handoff together.

## Design-only workflow
The owner explicitly excludes Unity integration here. Keep `HumanFighter/`, `DarkFighter/`, `fighter-gear.tsv`, and `PROGRESSION-TABLE.md` paths stable for the separate implementation agent. The two old generator-delimited sections of the progression table are historical input; the canonical Shared overlays take precedence. Do not run or modify sibling Unity generators here.

Run from this repository root:
```sh
python3 tools/design/shared_registry.py --check
python3 tools/design/shared_fighter_reconciliation.py --check
python3 tools/design/shared_fighter_review.py --check
python3 tools/design/self_buff_policy.py
python3 -m unittest discover -s tools/design -p 'test_*.py'
python3 tools/design/build_wiki.py --output _site
```

`wiki/` contains the site shell, not a separate design database. The build resolves canonical records into a read-only site. Generated `_site/` is ignored. See `docs/maintenance/path-map.json` for moved files. Preserve history; no unapproved runtime changes.

## Owner asset authorization and canonical client
The owner explicitly states that all project assets were purchased and belong to them, and authorizes their use in this project, including skill and equipment icons in the published design wiki. Do not repeatedly ask for purchase confirmation. This records the owner's authorization, not an independent audit of third-party license terms. The canonical client and asset source is `rudamaia/l2moba`, the imported Fineage copy. `l2assets` is superseded and is not a dependency; do not clone or use it for new work. Prefer original icons from l2moba, deduplicated by source identity; use public database references only for missing icons. Wiki work remains documentation-only; do not modify Unity.


## Owner-approved operation precedence — post-303 audit
Never treat delegated #292 as authority to override individual owner-approved operations or magnitudes. Preserve War Cry owner #24 as 60s/180s active on Warrior/Gladiator (Duelist #14 Master of Combat separate), Reflect Damage #190 as selected auxiliary-1 active 60s/90s at 10/15/20% reflect, and Attack/Defense Aura #202/#203 original 8/12% even after manual-input removal. Exactly two nonstack pairs currently explicit: Attack Aura/Might, Defense Aura/Shield; Rapid Shot/Haste stacks at 8/12% source Rapid Shot ranks. Other delegated fallback tune values unresolved; do not silently ratify them.


### Wiki publication and buff provenance
`.github/workflows/pages.yml` automatically runs on pushes to `main`; do not manually dispatch for ordinary wiki updates. `docs/design/self-buff-approval-audit.md` is the current provenance table for the #292 audit. Reference resolver output is keyed by source ID, never by same affected stat/family as a mandatory nonstack rule. Only explicit owner-approved 77/1068 and 91/1040 suppressions exist; 99/1086 stacks. Preserve explicit 197/256/312 numerical tuning and full original #300/#301 415/416. No source-only fallback grants.
