# Agent entry point

This is a **design repository** for the Interlude-to-MOBA adaptation. Begin with `AGENTS.md` and this page. Repository content is English; owner discussion may be Portuguese.

## Resume class design

Human Fighter and Dark Elf Fighter are the reviewed baseline. Elf Fighter joint audit of the delegated baseline is complete in decisions 308–335. The final Silver Ranger and Moonlight Sentinel review was explicitly delegated. Orc remains a separate review; numeric balance and runtime validation remain pending. Decision 305 closes the Dark Fighter starter binding review. The [coverage report](approval-coverage.json) and [design contract](../implementation/design-contract.json) describe the current baseline.

When design resumes, continue **Swordsinger (21)** and Sword Muse (100), then the Scout branches. Orc Fighter (44) follows only after the Elf review is complete. This follows the Elf/Orc direction recorded in the [historical handoff](handoff.md). Orc Fighter has original acquisition data and an unreviewed kit. Confirm the starting class for the next design session before recording any gameplay decisions.

```sh
python3 tools/design/design_query.py --class-id 44 --include-timeline --compact
python3 tools/design/context_index.py --class 44
python3 tools/design/skill_query.py --skill-id 3 --class-id 44 --rank 1
```

Use the [Fighter composition](../../Shared/fighter-composition.json) and the [shared rules](../../Shared/global-design-rules.json) as design references. Discuss which components fit the class, then record approved reuse and class-specific differences. The [progression table](../../PROGRESSION-TABLE.md) lists the remaining source-only classes. Runtime work and deferred balance validation stay in their respective handoffs.

## Find the relevant context

Use [the authority map](authority-map.json) to choose an editable record and distinguish evidence, approved clauses, proposals, history and generated views. Do not read the entire historical handoff or all class documents as a routine startup step.

From the repository root:

```sh
python3 tools/design/skill_query.py --skill-id 96 --class-id 7 --rank 1
python3 tools/design/design_query.py --class-id 106 --include-timeline --compact
python3 tools/design/context_index.py --check
python3 tools/design/context_index.py --skill 99
python3 tools/design/context_index.py --class 92
python3 tools/design/context_index.py --decision 303
python3 tools/design/context_index.py --impact Shared/rogue-design.json
```

The [generated agent index](agent-index.json) contains locators, **not resolved design authority**. Queries return bounded navigation context. Source eligibility, an occurrence in a file, a numeric decision reference and a legacy roster entry do not independently authorize a MOBA grant. Follow the returned locations and read the applicable clauses. An index freshness failure requires regeneration after inspecting the changes.

For a connector-only session, use the routing table below and fetch the relevant file at one fixed repository commit. The index is optional for simple, already-known routes; never load every historical document just to answer one skill question.

| Question | First read |
|---|---|
| Shared kits, equipment and offer groups | `Shared/fighter-composition.json` |
| Current shared rules and exclusions | `Shared/global-design-rules.json` |
| Archer shots, resources, selected Hawk Eye | `Shared/approval-clauses/archer.json` and `Shared/archer-design.json` |
| Rogue / Assassin controls and Rapid Shot | `Shared/rogue-design.json` |
| Buff provenance and exact stacking pairs | `Shared/approval-clauses/self-buff-families.json`, `Shared/self-buff-policy.json`, `docs/design/self-buff-approval-audit.md` |
| Talent reconciliation | `Shared/fighter-reconciliation-rules.json` |
| Elf class overrides | `Shared/elven-fighter-design.json` |
| Original skill identity/effects | `Reference/interlude-c6/index.json`, then the indicated skill shard |
| Source-only Mystic, Healer, Summoner, Support and Dwarf groupings | `Shared/source-only-families.json` |
| Original acquisition and ancestry | `Shared/source-acquisitions.json`, `Shared/class-hierarchy.json` |
| Why a design changed | Matching `Shared/approval-clauses/` records and `docs/history/decisions.md` |
| Architecture and migration work | `docs/architecture/design-data-architecture.md` |

## Work and finish

1. Pin the revision; query the entity and likely affected consumers. Read applicable approvals before changing semantics.
2. Edit the current owning record. Retain source evidence and legacy paths. A proposal does not become approved because an agent wrote it.
3. Regenerate the navigation index with `python3 tools/design/context_index.py --write`. Run the checks in `tools/design/README.md`, including the wiki UI checks after building the site.
4. Review the diff for accidental source-only grants, talent/natural confusion and historical prose leaking into current views. This project is main-only: do not create branches or pull requests. Commit and push directly to `main` after checking that `origin/main` is current; never force-push.

## Project workflow decision

The owner chose a single-branch workflow. `main` is the only working and publication branch; no project pull requests are used. Main-push validation and Pages deployment are the integration path. The PR validation workflow file is retained but is not part of the project's workflow.

See the [composition diagram and contract v2 guide](../architecture/design-data-architecture.md) for source limits, class deltas and implementation pointers. Use [generated coverage](approval-coverage.json) for current gaps and the [normalization audit](normalization-audit.md) for remaining review areas.

`handoff.md` preserves older session snapshots. Its historical “current” labels are not current state or authority over applicable approved records.
