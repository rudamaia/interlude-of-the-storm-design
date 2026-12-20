# Shared / Unique architecture

Decision 256 applies globally. Source acquisition records are evidence, not playable grants. Canonical definitions are keyed by original skill ID; class eligibility, rank acquisition, input bindings and talent selection are separate records. Shared definitions may be referenced by any eligible class, including partial racial intersections. Unique records are additions, exclusions or explicit overrides with decision references. Resolve ancestry first, then eligibility and approved overrides; never silently grant a source skill or duplicate an effect. Tap/Hold cooldowns are independent (254). Natural combat passives are automatic where eligible. Preserve historical decisions and flag conflicts rather than guessing.

Migration status: all twelve family design records now exist. Their source coverage is not gameplay approval. Canonical identity and the first policy overlay are available through the validator below; legacy class rows still require reconciliation before playable export.

## Current registries

- `class-hierarchy.json`: verified source ancestry for 89 classes.
- `resolved-source-trees.json`: inherited source acquisitions.
- `resolved-archetype-matrices.json`: candidate archetype comparisons covering all 89 classes; supersedes preliminary direct matrices for inherited comparisons.
- `global-design-rules.json`: approved global rules 230, 232, 234, 254, 256; advanced defensive variants remain subject to documented review.

These registries are not yet consumed by gameplay generators. Existing class documents may contain superseded statements; do not interpret them as overriding later decisions.

## Reproducible migration audit

- `skill-policy-overrides.json`: partial, scoped policy references keyed by immutable source ID. Unlisted IDs remain source identity only; listed IDs do not constitute playable grants.
- `registry-audit.json`: generated evidence from the two legacy Fighter class files. Explicit policy conflicts, repeated talent IDs and records outside source ancestry are review findings, not automatic edits. Distinct IDs sharing a name remain separate identities.

From the design repository root:

```sh
python3 shared_registry.py
python3 shared_registry.py --check
python3 shared_registry.py --registry
python3 -m unittest -v test_shared_registry
```

The tool independently recomputes inherited source rows and compares them to the stored resolved trees. It validates policy references and scopes, then reports legacy conflicts. The policy index is partial; exact effect-family equivalence, new talent alternatives, final playable inputs and runtime generator integration remain pending. The sibling Unity generators must not consume this source-only index as grants.

## Fighter reconciliation

`fighter-reconciliation-rules.json` records explicit dispositions of legacy conflicts, including approved replacement talent sets for Bladedancer, Shillien Templar and Spectral Dancer. `fighter-reconciliation-audit.json` is the generated review ledger. The source tables and legacy roster inputs are not altered; this does not authorize playable export.

```sh
python3 shared_registry.py
python3 shared_fighter_reconciliation.py
python3 shared_registry.py --check
python3 shared_fighter_reconciliation.py --check
python3 -m unittest -v test_shared_registry test_shared_fighter_reconciliation
```

The latest decision 154 excludes Relax/Vital Force; decision 159 replaces legacy level-5 class talents with Tattoos. Existing natural source acquisition evidence is retained. Unapproved replacements stay unresolved; design-key identifiers for owner-approved talents are migration identities, not runtime IDs.
