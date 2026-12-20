# Design tooling

Run from the repository root:

```sh
python3 tools/design/shared_registry.py --check
python3 tools/design/shared_fighter_reconciliation.py --check
python3 tools/design/shared_fighter_review.py --check
python3 tools/design/self_buff_policy.py
python3 -m unittest discover -s tools/design -p 'test_*.py'
python3 tools/design/build_wiki.py --output _site
```

The `fighter_*` reference calculators still represent historical numerical models, not an approved runtime implementation. The shared validators and wiki build consume the canonical records. Do not use a reference calculator to authorize a new grant.
