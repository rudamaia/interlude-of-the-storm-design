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
4. Review the diff for accidental source-only grants, talent/natural confusion and historical prose leaking into current views. Commit through the GitHub connector with a checked expected branch head.

The current architecture work adds navigation, freshness checks, targeted consistency fixes, a shared resolver pilot, and bounded machine-readable clause indexes. Sixty-five clauses over 73 targets cover decision 149 Human natural passive inheritance, decisions 239 and 241 natural passive and talent grants for Dark Fighter and Palus Knight, decision 280 Guard Stance/Shield Fortress conversion, approved active slots under decisions 14, 15, 24, 26, 34, 182, 187, 218, 226–227, 240, 242, 244–246, 252, 277, 293 and 298, Archer decisions 299–303, the Attack/Defense Aura family (202/203/292/303), delegated Elf progression #296, Elf song sequence #297, armor eligibility #294, global Tap/Hold cooldown policy #254, shared song/dance insufficient-MP handling #304, selected skill and build effects, including typed authored talent identities, and global rules 232/234/267 plus owner directions 278/298 and selected talent offers under 193/273/302 and shared Skill Mastery offers under 196, Accuracy/Vicious Stance and tier migrations under 279 and 285–290, and named talent identities under 264/265/272. The generated projection map currently reports 2,036 of 2,230 fields mapped across 89 classes (91.3%); the remaining 194 pointers are 77 natural, 78 slot and 39 talent fields. Unmapped means no migrated clause projection, not that authority is absent. The non-wiki class query uses the same resolved records as the wiki, validates selected talents, and traces Snipe/Archery no-extra-range effects. The clause index is not universal, and resolved class fields do not yet carry complete clause provenance. A versioned JSON Schema now rejects malformed clause records in CI. Broader field-level approval migration, complete semantic impact analysis and a certified implementation export remain **migration targets**, not completed capabilities. [The audit](../architecture/2026-12-21-consistency-audit.md) separates the observed problems from delivered fixes.

The versioned [implementation design contract](../implementation/design-contract.json) contains the resolved snapshot, field-to-clause links, open field pointers and preserved compatibility paths. It is schema-checked in CI and explicitly marked non-exportable for runtime until approval coverage and runtime mappings/validation are complete.

`handoff.md` preserves older session snapshots. Its historical “current” labels are not current state or authority over applicable approved records.
