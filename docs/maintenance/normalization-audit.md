# Skill tree normalization audit

The comparison uses the resolved design from commit `295d2f6` as its baseline. Review both field ownership and resolved output when moving a shared value.

| Records reviewed | Outcome |
|---|---|
| Mystic, Healer, Summoner, Support, Dwarf | Generate class names, skill names, eligibility and direct acquisition rows from source. Edit family groups and review notes in `Shared/source-only-families.json`. Existing paths remain compatible. |
| Archer, Warrior, self-buff policy | Link verified source ranks and remove duplicate Archer multipliers. Preserve selected-talent gates and existing source-only fallback scope. Treat 197 and 256 as adaptations and 312 as formula-derived. |
| Elf Fighter and Knight | Use the Elf Knight ancestor for class 99's cubic list. Separate Knight overlays continue to own their decision-scoped bindings. |
| Fighter starters, Rogue, Dagger, Dancer and Singer | Keep the current component owners. Similar eligibility and offer sets may have different authorization. Legacy rosters remain compatibility inputs. |

## Final review scope

The implemented trees are Human Fighter (16 reviewed stages), Dark Elf Fighter (11) and Elf Fighter (11). Use the [implementation contract](../implementation/design-contract.json) for exact ancestry, class deltas and field authority. The published wiki lists action identities with unprojected bindings separately from the key bar. Decision 305 confirms the [Dark Fighter starter layout](../design/dark-fighter.md) and closes its remaining binding review.

## Evidence and owner decisions

- Decision 305 closes the Dark Fighter starter bindings without changing the existing resolved kit.
- The source-only classes await class design approval. Source scopes and review candidates supply evidence for that review.
- Skill 1048 has an unresolved MP table. The [source evidence note](../research/c6-rank-table-evidence.md) records the pinned XML conflict and database comparisons.
- Rank bounds in the pinned catalog establish acquisition coverage. They cannot authenticate retail formulas or reconcile later client and server extracts.
