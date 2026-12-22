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

Pull requests run the same design checks through `.github/workflows/design-validation.yml`; that workflow does not deploy Pages.

The `fighter_*` reference calculators still represent historical numerical models, not an approved runtime implementation. The shared validators and wiki build consume the canonical records. Do not use a reference calculator to authorize a new grant.

## Shared design resolver

`tools/design/design_resolver.py` exposes `resolve_design(repository_root)`, which composes the current shared design records and original source evidence into class, skill, talent, binding, equipment and policy data. The wiki calls this module; `build_wiki.build_data()` remains a compatibility wrapper. The Archer composition pass is isolated as `apply_shared_archer_design(...)`; it retains the approved overlays and source-eligibility checks. A second, non-wiki consumer can query one class with `python3 tools/design/design_query.py --class-id 92`. It returns the same resolved class record plus source locators and an explicit warning that source eligibility is not approval.

The clause pilots cover owner-approved Human natural passive inheritance under decision 149, Guard Stance and Shield Fortress natural passives under decision 280, Dark Fighter/Palus Knight natural passive projections under decisions 239/241, approved active slots under decisions 14, 15, 24, 26, 34, 182, 187, 218, 226–227, 240, 242, 244–246, 252, 277, 293 and 298, Archer decisions 299–303, Attack Aura/Defense Aura under decisions 202, 203, 292 and 303, the selected Reflect Damage active slot under decision 190, Focus Chance active/input decisions 191/275, selected Deflect Arrow active buff decision 193, global Wisdom/Health talent exclusion decision 232, registered talent-family uniqueness decision 234, global Accuracy/Vicious Stance offers under decision 279 and tier migrations under decisions 285–290, build-conditioned Judgment/Esprit effects 194/195/196/291, the Power Break owner correction associated with decision 278, global Symbol exclusion directed by decision 298, global no-range amplification decision 267, armor eligibility decision 294, delegated Elf progression #296, Elf song groups under decision 297, Snipe resolution 273, and global Tap/Hold cooldown interactions under #254 and shared insufficient-MP handling under #304 (65 clauses, 73 targets). The generated map currently reports 2,036 of 2,230 resolved fields projected across 89 classes (91.3%); 77 natural, 78 slot and 39 talent fields remain unmapped. `Shared/approval-clauses/schema.json` validates each clause file structure and controlled properties; `approval_clauses.py --check` also validates history-heading references, JSON Pointers, declared scopes and overlapping field conflicts. Each clause declares an explicit resolved-output projection by source skill ID or resolved class-field pointer. Class queries attach refs only when class scope, optional source identity and output pointer match, including class-wide selection constraints and build effects. `class_query(..., selected_talent_ids=[...])` validates selections against the class ancestry and materializes approved Judgment, Esprit and Snipe/Archery range effects only when their talent is selected; without supplied selections, `build.selectionStatus` is `not_supplied` and no conditional effects are added. These mappings are validated projections, not complete field-level authority proof. Each class query also returns `provenance.fieldCoverage` with mapped and unmapped resolved-field pointers; unmapped is explicitly not interpreted as unapproved or pending. `python3 tools/design/approval_coverage.py --write` regenerates [`approval-coverage.json`](../../docs/maintenance/approval-coverage.json), and `--check` verifies it in CI. Hawk Eye decisions 192/275 are not projected onto current active slots because decision 302 converts the selected effect to a passive and supersedes the old slot assignment. Resolver extraction is complete for the current class records; broader approval-clause and legacy-input migration remains open as Stage 3 work.

`talent_family_audit.py` inventories canonical talent specialization records and reports same-stat candidate pairs with their current class offers and ancestry overlap. It does not infer an effect family from a shared stat. The only registered cross-ID family is Critical Power/Vicious Stance (193/312); the three same-stat P.Atk candidate pairs among 144/209/217 have no overlapping playable class ancestry in current offers and remain unclassified.

```sh
python3 tools/design/design_query.py --class-id 92
```

`design_contract.py --write` generates [`design-contract.json`](../../docs/implementation/design-contract.json), a versioned handoff containing resolved design data, per-field clause links, coverage, canonical inputs and compatibility paths. CI validates its schema and freshness. It remains non-exportable for runtime while authority projection is partial and runtime identity mappings and validation are absent.

`design_resolver.resolve_design()` validates the pinned hierarchy and acquisition records plus `HumanFighter/classes.json` and `DarkFighter/classes.json` against versioned schemas before composition. It checks class identity/parent references and source skill IDs across those files. The legacy roster sentinel parent `-1` is normalized to `null` only for the identity comparison; source data and stable file paths remain intact. Family-specific overlays remain a staged schema-migration task.
