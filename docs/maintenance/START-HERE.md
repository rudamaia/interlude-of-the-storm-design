# Agent entry point

This is a **design repository** for the Interlude-to-MOBA adaptation. Begin with `AGENTS.md` and this page. Repository content is English; owner discussion may be Portuguese.

## Find the relevant context

Use [the authority map](authority-map.json) to choose an editable record and distinguish evidence, approved clauses, proposals, history and generated views. Do not read the entire historical handoff or all class documents as a routine startup step.

From the repository root:

```sh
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
| Current shared rules and exclusions | `Shared/global-design-rules.json` |
| Archer shots, resources, selected Hawk Eye | `Shared/approval-clauses/archer.json` and `Shared/archer-design.json` |
| Rogue / Assassin controls and Rapid Shot | `Shared/rogue-design.json` |
| Buff provenance and exact stacking pairs | `Shared/approval-clauses/self-buff-families.json`, `Shared/self-buff-policy.json`, `docs/design/self-buff-approval-audit.md` |
| Talent reconciliation | `Shared/fighter-reconciliation-rules.json` |
| Elf class overrides | `Shared/elven-fighter-design.json` |
| Original skill identity/effects | `Reference/interlude-c6/index.json`, then the indicated skill shard |
| Original acquisition and ancestry | `Shared/source-acquisitions.json`, `Shared/class-hierarchy.json` |
| Why a design changed | Relevant section of `docs/history/decisions.md`; for the Archer 299–303 and Aura/self-buff 202/203/292/303 pilots, use the matching file in `Shared/approval-clauses/` and run its validator |
| Architecture and migration work | `docs/architecture/design-data-architecture.md` |

## Work and finish

1. Pin the revision; query the entity and likely affected consumers. Read applicable approvals before changing semantics.
2. Edit the current owning record. Retain source evidence and legacy paths. A proposal does not become approved because an agent wrote it.
3. Regenerate the navigation index with `python3 tools/design/context_index.py --write`. Run the checks in `tools/design/README.md`, including the wiki UI checks after building the site.
4. Review the diff for accidental source-only grants, talent/natural confusion and historical prose leaking into current views. This project is main-only: do not create branches or pull requests. Commit and push directly to `main` after checking that `origin/main` is current; never force-push.

## Project workflow decision

The owner chose a single-branch workflow. `main` is the only working and publication branch; no project pull requests are used. Main-push validation and Pages deployment are the integration path. The PR validation workflow file is retained but is not part of the project's workflow.

The design architecture provides navigation, freshness checks, a shared resolver, scoped authority projections and versioned schemas for family and policy records. One hundred and eight clauses over 128 targets cover natural passive inheritance/conversions, approved active slots, reviewed talent offers, global selection constraints, armor eligibility, Elf progression/songs, cooldown interactions and build-conditioned effects. Mapped Human Fighter and Dark Fighter kit fields carry scoped approval provenance, including the owner-delegated Dark Fighter descendants. Decision 303 projects Rapid Shot's natural passive identity only to its source-eligible classes. The generated projection map reports 2,231 of 2,235 fields mapped across 89 classes (99.8%); the four unmapped pointers are Dark Fighter starter action identities. The coverage report ties them to decision 239, which leaves their exact bindings subject to Human binding reconciliation. They are explicit unresolved authority fields, not silent gaps. The [semantic impact map](semantic-impact.json) links clauses to resolved class fields and marks policy-only and superseded clauses; the Adventurer Esprit offer is explicit as a tier-25 offer inherited from Treasure Hunter. Lineage 2 acquisition evidence establishes where Esprit exists in the source tree; decision 195 establishes the approved talent offers and their levels. The non-wiki class query and wiki consume the same resolved records. The [progression matrix](../../PROGRESSION-TABLE.md) is generated from that resolver, lists reviewed rows and separates source-only class identities; CI checks its freshness. The previous table is preserved as a labeled historical snapshot. The design contract lists the four unresolved bindings and keeps runtime export disabled pending implementation mappings and runtime validation. See the [architecture plan](../architecture/design-data-architecture.md) and [audit](../architecture/2026-12-21-consistency-audit.md) for the boundaries and evidence.

The versioned [implementation design contract](../implementation/design-contract.json) contains the resolved snapshot, field-to-clause links, open field pointers and preserved compatibility paths. It is schema-checked in CI and explicitly marked non-exportable for runtime until approval coverage and runtime mappings/validation are complete.

`handoff.md` preserves older session snapshots. Its historical “current” labels are not current state or authority over applicable approved records.
