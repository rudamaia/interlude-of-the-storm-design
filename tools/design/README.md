# Design tooling

Run from the repository root:

```sh
python3 tools/design/context_index.py --check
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

The `fighter_*` reference calculators still represent historical numerical models, not an approved runtime implementation. The shared validators and wiki build consume the canonical records. Do not use a reference calculator to authorize a new grant.
