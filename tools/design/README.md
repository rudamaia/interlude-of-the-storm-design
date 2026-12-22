# Design tooling

Run from the repository root:

```sh
python3 tools/design/context_index.py --check
python3 tools/design/approval_clauses.py --check
python3 tools/design/approval_coverage.py --check
python3 tools/design/design_contract.py --check
python3 tools/design/shared_registry.py --check
python3 tools/design/shared_fighter_reconciliation.py --check
python3 tools/design/shared_fighter_review.py --check
python3 tools/design/self_buff_policy.py
python3 tools/design/progression_docs.py --check
python3 -m unittest discover -s tools/design -p 'test_*.py'
python3 tools/design/build_wiki.py --output _site
node tools/design/test_wiki_ui.js
```

## Bounded agent context

```sh
python3 tools/design/context_index.py --skill 99
python3 tools/design/context_index.py --class 92
python3 tools/design/context_index.py --decision 303
python3 tools/design/context_index.py --impact Shared/rogue-design.json
```

These queries locate existing evidence and design references; they do not resolve approval or authorize grants. They reject a stale index. After inspecting changes to indexed inputs, regenerate with `python3 tools/design/context_index.py --write`, then run the checks above. Commit the source changes and regenerated index together. See [the entry point](../../docs/maintenance/START-HERE.md) for routing and [the architecture plan](../../docs/architecture/design-data-architecture.md) for migration boundaries.

Main pushes trigger the Pages workflow, which runs the design test suite and repository checks before publishing. The pull-request validation workflow remains in the repository but is dormant under the documented main-only policy.

The `fighter_*` reference calculators still represent historical numerical models, not an approved runtime implementation. The shared validators and wiki build consume the canonical records. Do not use a reference calculator to authorize a new grant.

## Shared design resolver

`tools/design/design_resolver.py` exposes `resolve_design(repository_root)`, which composes the current shared design records and original source evidence into class, skill, talent, binding, equipment and policy data. The wiki calls this module; `build_wiki.build_data()` remains a compatibility wrapper. The Archer composition pass is isolated as `apply_shared_archer_design(...)`; it retains the approved overlays and source-eligibility checks. A second, non-wiki consumer can query one class with `python3 tools/design/design_query.py --class-id 92`. It returns the same resolved class record plus source locators and an explicit warning that source eligibility is not approval.

The clause index now projects approved natural passive inheritance and conversions, armor eligibility, active slots, cooldown interactions, global selection constraints, Elf progression and songs, and reviewed talent offers/effects. Recent talent projections include Knight decisions 131/132/151/172/173/180/188/200/280/208/231/235/237/238/253/258–266, Rogue decisions 195/208/263/269/291, Archer decisions 210/267, and Dark Fighter namespaced offers; superseded Critical Power remains excluded by decision 291. Decisions 2, 5, 6, 7, 9, 10, 14, delegated third-job decisions 17–19 and 25 project their exact Human Fighter fields. Decision 94 projects the delegated Dark Fighter descendant kits and natural passives; the four starter action identities remain explicitly unmapped under decision 239 until Human binding reconciliation; decision 303 projects Rapid Shot's natural passive identity only to its source-eligible classes. The validator checks clause schemas, decision headings, JSON Pointers, declared scopes and overlaps (108 clauses, 128 targets). The generated map reports 2,231 of 2,235 resolved fields projected across 89 classes (99.8%); four Dark Fighter starter slot identities remain unmapped because decision 239 leaves exact bindings subject to Human binding reconciliation; no talent fields remain unmapped. Coverage distinguishes this explicit authority gap from ordinary missing projection, and otherwise does not infer approval or pending status. Stage 3 migration is complete for the current resolved model: all remaining class fields are explicitly identified, including the four decision-239 starter bindings that await owner-authorized reconciliation. The generated [semantic impact map](../../docs/maintenance/semantic-impact.json) reverses projected clauses into affected classes and fields; it is navigational evidence, not a runtime dependency graph, and reports no unresolved resolved-class projection clauses. `Shared/approval-clauses/schema.json` validates each clause file structure and controlled properties; `approval_clauses.py --check` also validates history-heading references, JSON Pointers, declared scopes and overlapping field conflicts. Each clause declares an explicit resolved-output projection by source skill ID or resolved class-field pointer. Class queries attach refs only when class scope, optional source identity and output pointer match, including class-wide selection constraints and build effects. `class_query(..., selected_talent_ids=[...])` validates selections against the class ancestry and materializes approved Judgment, Esprit and Snipe/Archery range effects only when their talent is selected; without supplied selections, `build.selectionStatus` is `not_supplied` and no conditional effects are added. The generated coverage map validates each resolved field against declared class, identity and output-pointer scopes; its four unmapped pointers remain explicit blockers rather than inferred approvals. Each class query also returns `provenance.fieldCoverage` with mapped and unmapped resolved-field pointers; unmapped is explicitly not interpreted as unapproved or pending. `python3 tools/design/approval_coverage.py --write` regenerates [`approval-coverage.json`](../../docs/maintenance/approval-coverage.json), and `--check` verifies it in CI. Hawk Eye decisions 192/275 are not projected onto current active slots because decision 302 converts the selected effect to a passive and supersedes the old slot assignment. The architecture migration is complete for the current resolved model; all four unmapped slot identities remain explicitly blocked under decision 239.

`talent_family_audit.py` inventories canonical talent specialization records and reports same-stat candidate pairs with their current class offers and ancestry overlap. It does not infer an effect family from a shared stat. The only registered cross-ID family is Critical Power/Vicious Stance (193/312); the three same-stat P.Atk candidate pairs among 144/209/217 have no overlapping playable class ancestry in current offers and remain unclassified.

```sh
python3 tools/design/design_query.py --class-id 92
```

`python3 tools/design/semantic_impact.py --write` generates [`semantic-impact.json`](../../docs/maintenance/semantic-impact.json), a reverse map from each approval clause to resolved class-field pointers. The unit suite checks freshness, exact Elf scope, policy-only interactions, the superseded Critical Power offer and the projected Adventurer Esprit offer.

`design_contract.py --write` generates [`design-contract.json`](../../docs/implementation/design-contract.json), a versioned handoff containing resolved design data, per-field clause links, coverage, canonical inputs and compatibility paths. CI validates its schema and freshness. It remains non-exportable for runtime because four starter bindings await owner-authorized reconciliation and runtime identity mappings and validation are outside this repository.

`progression_docs.py --write` regenerates the stable [`PROGRESSION-TABLE.md`](../../PROGRESSION-TABLE.md) path from the shared resolver. It shows the 38 reviewed class records and lists the 51 source-only class identities separately without turning source rows into grants. The prior table is archived under [`docs/history/progression-table-legacy.md`](../../docs/history/progression-table-legacy.md). The freshness regression runs in the main-push test suite.

`design_resolver.resolve_design()` validates the pinned hierarchy and acquisition records, both legacy rosters, every `Shared/*-design.json` family overlay, and the global rule, self-buff, policy-override and tattoo records against versioned schemas before composition. The shared validator also checks numeric class and skill references in explicitly named reference fields, class identity/parent references, ancestry cycles and source-acquisition identities. The legacy roster sentinel parent `-1` is normalized to `null` only for the identity comparison; source data and stable file paths remain intact. Schemas validate record shape and types; approval clauses remain the authority source.
