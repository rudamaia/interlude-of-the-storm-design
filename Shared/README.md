# Shared / Unique architecture

Decision 256 applies globally. Source acquisition records are evidence, not playable grants. Canonical definitions are keyed by original skill ID; class eligibility, rank acquisition, input bindings and talent selection are separate records. Shared definitions may be referenced by any eligible class, including partial racial intersections. Unique records are additions, exclusions or explicit overrides with decision references. Resolve ancestry first, then eligibility and approved overrides; never silently grant a source skill or duplicate an effect. Tap/Hold cooldowns are independent (254). Natural combat passives are automatic where eligible. Preserve historical decisions and flag conflicts rather than guessing.

Migration status: source-acquisitions.json is direct source rows; rogue-source-matrix.json is source intersection; rogue-design.json is initial design migration, not runtime authority. Remaining archetypes, source XML effects, inheritance, talent conflicts, generators and tests are pending.

## Current registries

- `class-hierarchy.json`: verified source ancestry for 89 classes.
- `resolved-source-trees.json`: inherited source acquisitions.
- `resolved-archetype-matrices.json`: candidate archetype comparisons covering all 89 classes; supersedes preliminary direct matrices for inherited comparisons.
- `global-design-rules.json`: approved global rules 230, 232, 234, 254, 256; advanced defensive variants remain subject to documented review.

These registries are not yet consumed by gameplay generators. Existing class documents may contain superseded statements; do not interpret them as overriding later decisions.
