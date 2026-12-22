# Design tooling

Run from the repository root:

```sh
python3 tools/design/context_index.py --check
python3 tools/design/approval_clauses.py --check
python3 tools/design/approval_coverage.py --check
python3 tools/design/semantic_impact.py --check
python3 tools/design/design_contract.py --check
python3 tools/design/shared_registry.py --check
python3 tools/design/source_family_views.py --check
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

See the [architecture and v2 consumer guide](../../docs/architecture/design-data-architecture.md) for the flow diagram, source audit and focused queries. Regenerate projections after editing the owning records. Run the navigation index last.

```sh
python3 tools/design/source_family_views.py --write
python3 tools/design/approval_coverage.py --write
python3 tools/design/semantic_impact.py --write
python3 tools/design/design_contract.py --write
python3 tools/design/progression_docs.py --write
python3 tools/design/context_index.py --write
```

`talent_family_audit.py` inventories canonical talent specialization records and reports same-stat candidate pairs with their current class offers and ancestry overlap. It does not infer an effect family from a shared stat. The only registered cross-ID family is Critical Power/Vicious Stance (193/312); the three same-stat P.Atk candidate pairs among 144/209/217 have no overlapping playable class ancestry in current offers and remain unclassified.
