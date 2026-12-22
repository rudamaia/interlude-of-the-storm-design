# Design data architecture

## Editing and reading the current design

Start with one skill or class. Use the [authority map](../maintenance/authority-map.json) for ownership and the [tooling guide](../../tools/design/README.md) for regeneration and checks.

```sh
python3 tools/design/skill_query.py --skill-id 96 --class-id 7 --rank 1
python3 tools/design/design_query.py --class-id 106 --include-timeline --compact
python3 tools/design/skill_source.py audit --tables
```

```mermaid
flowchart TD
  C6["Pinned C6 XML and rank tables"] --> S["Skill ID and source rank"]
  A["Acquisitions and ancestry"] --> S
  S -->|explicit inheritance| P["Shared policy and scoped design changes"]
  T["Shared kit templates and named offer sets"] --> R["Resolve each reviewed class"]
  P --> R
  L["Previous stage of this lineage"] -->|selected components| R
  D["Class differences and approved evolutions"] --> R
  R --> Q["Class, skill and progression queries"]
  R --> W["Wiki and progression table"]
  R --> H["Design contract v2"]
  A --> F["Generate source-only family views"]
  G["Source-only family IDs and review notes"] --> F
  S -->|evidence| Q
  S -->|coverage and digests| H
  B["Scoped approval clauses"] --> Q
  B -->|field references| H
```

| Edit once | Owner | How consumers use it |
|---|---|---|
| Original identity and ranks | `Reference/interlude-c6/` | Keep XML intact. Use a numeric ID and a 1-based rank. The catalog reports ambiguous or missing evidence. |
| Original eligibility | `Shared/source-acquisitions.json` and `Shared/class-hierarchy.json` | Follow direct rows through ancestry. Preserve the original level and SP separately from MOBA milestones. |
| Adaptation of an effect | Relevant `Shared/*-design.json` or `Shared/self-buff-policy.json` | Reference the original skill and record the approved differences. For an unchanged multiplier, `magnitude.inherit` names the source table and transformation. The loader checks the active XML and materializes the ranks. |
| Shared equipment, abilities and offers | [Fighter composition](../../Shared/fighter-composition.json) and the referenced family records | Import the component needed by a class. A whole kit can come only from an earlier stage of its own ancestry. Older rosters still supply fields outside the templates. |
| Class-specific behavior | Family bindings, extensions, reconciliation and Elf overrides | Apply a scoped delta. A binding replaces both gestures on a key unless the component explicitly extends it. Alternatives on one gesture require disjoint equipment or charge conditions. |
| Why a field applies | `Shared/approval-clauses/` and decision history | Use the explicit field, source and class scopes. Follow supersession before editing an owner. |

For example, follow `rogue-design.json#sharedControls` to the base gestures, weapon requirements and `extensions.bleedHoldQ`. The extension names the classes and decisions that grant it. The original acquisition table also lists Assassin. Acquisition alone cannot activate the extension. Compare the first query above with class 22 or 35.

The catalog audit checks IDs and rank bounds for the acquisitions present in this repository. It cannot establish the completeness of the original game, authenticate retail behavior, or verify every historic server extract and database citation. The skill query preserves raw XML names and values for selected cost, power, range and timing fields. Missing fields imply no default. Legacy Fighter extracts remain separate evidence. Only explicitly modeled inheritance reads through to an effective MOBA value.

Edit class IDs and review notes for the five source-only families in [source-only-families.json](../../Shared/source-only-families.json). Generate their existing family files with `source_family_views.py --write`. The generator resolves ancestry and copies direct acquisition levels for display. The files retain their existing paths, record shapes and source-only status.

Use `skill_source.py audit --tables` when relying on a specific original value. It audits active XML tables separately from acquisition coverage and exits nonzero on conflicts. See the [source evidence note for skill 1048](../research/c6-rank-table-evidence.md).

Use `--compact` for class queries when field pointers and clause IDs are sufficient. Drop the flag for complete clause projections and source rows. Skill queries with a class ID report source acquisition alongside the resolved presence for that class.

When a clause projects its full inline source skill scope, set `sourceSkillIdsFromScope` on that output. Keep explicit ID lists for subsets. The loader expands references before building the existing class query and contract formats.

## Implementation handoff v2

[Design contract](../implementation/design-contract.json) · [Schema](../../Shared/schemas/design-contract.schema.json) · [Coverage and open pointers](../maintenance/approval-coverage.json) · [Impact by clause](../maintenance/semantic-impact.json)

1. Check `schemaVersion` and `readiness`. A source-only class has no reviewed stage. Unity entity mapping and runtime validation remain separate work.
2. Read `resolvedDesign.classes[id].ancestry` in order and look up each reviewed ID in `progressionStages`. Each stage appears once. Added and removed slot pointers are relative to `resolvedDesign`. Removals refer to the previous reviewed stage. Inspect its authority as well.
3. Read class milestones separately from talent selection tiers. A null tier means this stage offers no choices. The timeline query adds original acquisition row references and tracks continued ranks. A slot change alone establishes no skill evolution.
4. **Breaking change from v1.** `classFieldAuthority[id].mapped[path]` now holds clause IDs. Dereference each ID in `clauseIndex` to obtain its scope and targets. The field path is relative to the class. Keep unmapped fields unresolved, including the starter bindings under decision 239.
5. Use `designHashSha256` for the canonical JSON of `resolvedDesign` only. Compare `sourceAudit.provenance` for the manifest, shard and acquisition digests. Rebuild the contract to check changes to authority or progression metadata.

## Original architecture plan and rationale

The following plan records the migration goals and baseline. The editing routes and v2 interface above describe the current implementation.

## Outcome

An approved design fact should have one editable owner, an explicit scope, a traceable authorization and one deterministic interpretation. The wiki, agent context and future implementation handoff should be projections of that interpretation. Agents should locate a skill or class through a small, current context packet rather than reconstructing the project from accumulated session summaries.

Keep the current Git repository, JSON records and Python tooling. Introduce stronger contracts and a common design resolver incrementally. The repository already has valuable pinned evidence, stable source IDs, ancestry and regression tests; wholesale replacement would create unnecessary migration risk.

The [baseline audit](2026-12-21-consistency-audit.md) records concrete evidence and distinguishes fixed presentation defects from remaining architectural work. Start routine agent work at [START-HERE](../maintenance/START-HERE.md).

## 1. Separate four kinds of information

| Layer | Question answered | Ownership | Rule |
|---|---|---|---|
| Original evidence | What does the pinned Interlude server dataset contain? | `Reference/`, source acquisition and ancestry records | Preserve source revision, path, rank, operation, units and extraction provenance. Evidence is not a MOBA grant. |
| Approved design | What has the owner approved for this adaptation? | Scoped definitions, grants, talents, bindings, overrides and decision clauses | Approval applies to particular fields and eligible classes. Proposals remain separate. |
| Resolved design | What is the effective design for this class, stage and selection? | Deterministic shared resolver | Produce values together with provenance, exclusions and unresolved dependencies. Never silently resolve incompatible approvals. |
| Projections | How do people, agents and implementation consumers inspect it? | Generated wiki data, indexes, documentation and versioned handoff | No independent game rules in a renderer or a generated index. |

The pinned C6 server source is reproducible reference evidence. It is not, by itself, proof that every behavior exactly matches official retail. Record source confidence separately from owner approval.

## 2. Model identity, behavior and eligibility separately

Preserve numeric source IDs, but namespace references in new contracts: `skill:99`, `class:92`, `decision:303`. A skill number, class number, talent tier and decision number must never collide during indexing. Display names and aliases support search; they do not establish identity. Ambiguous aliases return multiple IDs.

The normalized target records should distinguish the following concepts:

| Concept | Minimum information | Example of a mistake it prevents |
|---|---|---|
| Skill identity | Stable ID, source ID(s), aliases, source revision | Merging different skills that share a name |
| Effect | Operation, affected stat, value, unit, formula basis, conditions | Confusing +100% of a passive contribution with doubling the entire character stat |
| Source acquisition | Original class, original level, skill rank, direct/inherited origin | Treating L2 level 58 as a MOBA team milestone |
| Design grant | Skill reference, class scope, acquisition rule, decision clause | Treating source eligibility as a grant |
| Talent offer | Shared talent ID, tier, eligible lineage, selection group | Granting a selected passive unconditionally |
| Input binding | Skill reference, key, tap/hold, class stage, equipment predicate | Giving later-job skills to earlier classes or coupling independent cooldowns |
| Evolution/exclusion | Replaced skill, successor, scope, explicit authorization | Keeping both Power Shot and Double Shot after an approved evolution |
| Interaction | Exact participating effects, stacking/suppression rule, scope | Inferring nonstack behavior from a shared stat or family |
| Implementation mapping | Design version, runtime ID mapping, unresolved dependencies | Claiming design review is a tested Unity implementation |

Use shared definitions and references for common skills and talent offers. Class records contain lineage choices, additions, replacements and explicit exceptions. A class-specific exception must identify the shared rule it overrides; copying the whole skill into each class reintroduces drift.

Typed units are necessary for rank effects and timing: milliseconds and seconds cannot be interchangeable; percentage points, additive amounts and multiplicative factors must be distinct. Separate physical and magical skill costs/reuse. A value marked unknown is not zero, and a source value is not automatically an approved balancing value.

## 3. Make authority field-specific

Do not implement a universal “highest decision number wins” rule. A later decision can change activation while retaining magnitude, eligibility and talent selection. A delegated family policy cannot silently invalidate an explicit owner-approved skill behavior.

The future decision-clause schema should contain:

- A stable clause ID, decision ID and revision identity. Historical repeated decision headings must remain distinct evidence locations.
- Approval kind and evidence: direct owner approval, a documented delegation, proposal, rejection or supersession. An agent-authored summary is not new approval.
- Subject entity, affected fields and exact scope: classes/lineages, stage, equipment and selection predicates where applicable.
- The authorized operation or value and its source evidence, if applicable.
- Explicit `supersedes` links to the particular prior clauses or field scopes being replaced.
- The limits of a delegation, so a delegated change cannot claim broader authority than was given.

For example, decision 303 authorizes Rapid Shot's original rank strength and stacking with Haste. It does not approve new suppression rules for every attack-speed effect, convert other buffs or revise unrelated class grants. Decisions 300/301 approve natural resource passives with specific ancestry; decision 302 preserves Hawk Eye's selected-talent gate.

The resolver should reject two incompatible applicable approved clauses unless their relationship explicitly resolves the overlap. Return an actionable conflict containing both evidence locations, field and scope. Continue unrelated work, but block the affected semantic result from implementation export. Historical records and rejected proposals can coexist without being treated as current conflicts.

Do not infer the entire historical approval graph automatically from prose. First index the evidence; then migrate clauses for one family, compare them to the exact owner decisions, and mark unmigrated areas honestly.

## 4. Separate independent readiness states

A single prose `status` cannot communicate all of these dimensions reliably:

| Axis | Example states |
|---|---|
| Evidence | missing, extracted, verified against pinned source, conflicting sources |
| Approval | source-only, proposed, approved within delegation, owner-approved, rejected, superseded |
| Numbers | source reference only, explicitly approved, pending tuning |
| MOBA acquisition | unmapped, explicitly mapped, validated |
| Resolution | unresolved dependency, resolved, contradictory |
| Implementation | not exported, contract exported, implemented, runtime validated |

A reviewed class can still have an unmapped source rank. A source-only candidate can have perfectly verified numbers. A selected passive can be approved while its runtime behavior is unimplemented. These are useful states, not reasons to invent missing values.

## 5. Build one resolver and keep views passive

Extract the semantic work from `tools/design/build_wiki.py` into a shared Python module in small steps. The exact new filename is an implementation detail; its interface must accept explicit inputs and produce stable, serializable resolved records.

The target resolution sequence is:

1. Load and validate the source manifests, class hierarchy and approved design records.
2. Resolve ancestry and original eligibility while keeping original and MOBA levels distinct.
3. Apply authorized shared grants, exclusions, evolutions and scoped class overrides.
4. Resolve natural acquisition, talent offers/selection and input bindings as separate outputs.
5. Validate conflicts and emit each effective field with its supporting rule and evidence references.

No arbitrary file ordering, implicit last-write-wins dictionaries or renderer-specific corrections should establish design precedence. Exact source-provider interactions should be read from their owning policy. The small suppression-policy refactor delivered with this work demonstrates that rule using the existing data without changing approved pairs.

The wiki should render resolved data. Skill pages, class trees, passive lists, talent cards and search results must agree. Older descriptions should be explicitly historical until a generated current description exists. Original numeric source tables can remain separately visible and clearly labeled.

Preserve known-correct current output while extracting the resolver, with semantic comparisons across all reviewed classes. Record intentional bug corrections separately; blindly freezing every current screenshot would preserve known defects.

## 6. Generate maps that answer actual agent questions

| Map | Useful query | Authority boundary |
|---|---|---|
| Skill identity/source map | Where are skill 416 and its original ranks? | A locator is not a grant. |
| Class ancestry map | What does Ghost Sentinel inherit and where are its overrides? | Original ancestry is separate from approved kit composition. |
| Decision-clause map | What fields did decision 303 authorize? | Explicit projections are validated; unprojected approvals remain visible. |
| Reverse dependency map | Which classes, views and tests can this change affect? | Discovered references are labeled; incomplete coverage must be visible. |
| Pending-work map | Is this blocked by approval, research, values or level mapping? | Pending work is typed and tied to entities, not copied into every document. |
| Approval coverage map | Which current class fields have explicit migrated projections? | Missing projection is not interpreted as missing approval. |
| Editing/authority map | Which record should I edit, and what must be regenerated? | Navigation has no independent gameplay values. |

The current `context_index.py` provides the first navigation layer: stable-ID lookups, original evidence locations, class and decision references, bounded responses and freshness checking. It deliberately does not claim complete semantic impact or resolved approval precedence.

Each index build must be reproducible from declared inputs, including the generator. This repository uses a main-only workflow: changes are committed and pushed directly to `main`, and main-push CI/Pages is the validation and publication path. The retained pull-request validator is dormant under this project decision. Store fingerprints without a changing timestamp or a self-referential final commit hash. Detect changed, added and removed inputs. A stale index should fail `--check` and queries rather than silently deliver outdated context. Use commit-pinned reads in connector-only sessions.

Use file paths and JSON Pointers for precise JSON locations. JSON Pointer is defined by [RFC 6901](https://www.rfc-editor.org/rfc/rfc6901). Markdown heading/line locators are tied to the input fingerprint and are navigation evidence, not durable clause identities.

The class query reports which effective fields have a migrated clause projection and lists the unmapped pointers without inferring an approval state. `tools/design/approval_coverage.py` regenerates the repository-wide per-class coverage map and CI checks it for freshness. The target context response should distinguish: current resolved facts, supporting approvals, original evidence, historical alternatives, unresolved items and likely affected consumers. Bound the default output; provide more detail explicitly. For an ambiguous request, expose the ambiguity instead of picking a skill by name.

## 7. Maintenance protocol for agents

**At entry:** read the short contract, pin the repository revision, check index freshness and query the task's entities. Read only the relevant current records and their evidence. The old mandatory multi-document startup is replaced with this targeted route.

**Before editing:** identify the owning record, applicable authorizations and affected scope. Reuse existing approvals. Distinguish routine synchronization from a new design choice requiring the owner. Never infer approval from a generated summary.

**When editing:** change the owning design record once, preserve original evidence and explicitly record any approved supersession. Avoid adding a second current value to a handoff, class prose and wiki code. Update explanatory text by reference or generation.

**Before publication:** regenerate derived artifacts, inspect the semantic diff and run validation. Check the current `origin/main` head, commit directly on `main`, then push a fast-forward update. Do not create a topic branch or pull request, and do not force-push. If another change advanced `main`, reconcile it and rerun the affected validations before pushing.

For parallel work, assign ownership by entity or file and keep a single integration step. Shared files such as global rules and approval clauses need a single writer per change. A task's working revision and touched entities belong in operational metadata, not game definitions.

Automatic maintenance means **agents regenerate and CI verifies on changes**. It does not require a scheduled agent repeatedly rewriting the repository. CI should report stale output and semantic conflicts; it should not invent approvals or endlessly commit its own generated files.

## 8. Validation gates

| Gate | Must reject | Current delivery / remaining work |
|---|---|---|
| Shape and units | Missing required fields, invalid enum/type, ambiguous units | Versioned schemas now validate approval clauses, hierarchy, acquisitions, reviewed rosters, every family overlay and global policy record. Numeric class/skill references are checked in explicitly named reference fields. |
| Identity and references | Unknown source/class IDs, broken pointers, duplicate identities, cyclic ancestry | Resolver validation checks class and skill identities, ancestry, overlay references, clause targets and generated class-field projections. |
| Approval and scope | Source-only grant, unjustified supersession, delegated scope overreach | Clause validation checks evidence headings, explicit projections, declared class/skill/talent scopes and overlapping target fields. The coverage artifact enumerates every current resolved field; four Dark Fighter starter identities remain explicitly unmapped under decision 239. |
| Shared behavior | Incorrect talent gate, illegal class grant, binding collision, duplicated evolving skill | Resolver/query parity covers all 89 class outputs; reviewed grants, selected-talent gates, and wiki behavior have positive and negative regressions. Source-only identities stay outside playable class kits. |
| Interactions | Duplicate exact pairs, unknown IDs, simultaneous suppression and stacking | Implemented for the current suppression policy. |
| Projection consistency | Resolved passive hidden by historical audit status, obsolete family rules in UI | Confirmed defects fixed with positive and negative UI regression cases. |
| Freshness | Old index, progression document or contract after input or generator change | Implemented by generated navigation, progression and contract checks in CI. |
| Export readiness | Unresolved approvals, units or MOBA acquisition mapped as if complete | The versioned design contract reports all 89 resolved classes, field coverage, canonical inputs, compatibility paths and the four unresolved starter identities. It keeps runtime export false until implementation mappings and runtime validation exist. |

Use [JSON Schema](https://json-schema.org/understanding-json-schema/reference/object) for structural validation of normalized records, including required fields and controlled properties. Schemas cover approval clauses; hierarchy and source acquisitions; both reviewed legacy rosters; all family design overlays; global design rules; self-buff policy; skill policy overrides; and the tattoo catalog. The resolver checks class IDs, parent identity, ancestry, source skill references and class/skill references from the explicitly named reference fields. Schema validation alone cannot prove that an owner approved a gameplay change; semantic approval and inheritance checks remain explicit code.

## 9. Migration sequence and acceptance criteria

| Stage | Deliverable | Completion criterion |
|---|---|---|
| 0 — Navigation and verified repairs | Short entry point, authority map, generated index, stale check, fixed current contradictions | Existing design tests and new regressions pass; an agent can locate a skill/class/decision without reading the complete handoff. |
| 1 — Archer pilot | Typed records and explicit clauses for shared progression and decisions 299–303 | All six Archer descendants agree across class, skill and talent views; no unapproved grants; every changed field has evidence. |
| 2 — Shared resolver | Extract current composition into a reusable module | Wiki and query consumers receive the same resolved records; no new design decisions in renderers; semantic parity except documented fixes. |
| 3 — Family-by-family migration | Migrate remaining approved shared talents, class overrides and interactions | Complete for the current resolved model: each mapped field has a scoped clause projection; every unmapped field is enumerated. Four Dark Fighter starter bindings remain explicitly unresolved under decision 239. Source-only family candidates remain separate from playable grants. |
| 4 — Generated current documentation | Current class sheets, progression and explanations from resolved design | Complete: the wiki and non-wiki query consume the same resolver output, and the stable progression path is generated from that output. Historical source material is archived and source-only classes remain visibly separate. |
| 5 — Implementation handoff | Versioned design contract, manifest, unresolved list and compatibility mapping | Complete for this design repository: the separate implementation consumer can identify approved projections, exact unmapped fields and runtime-export limits. Runtime validation remains a separate implementation record. |

The Archer pilot must include positive and negative cases: Power Shot evolves into Double Shot; Lethal Shot is third-class only; tap/hold cooldowns are independent; Spirit remains natural on all six descendants; Blessing is absent from Dark Elf Archers; Hawk Eye remains selected; Rapid Shot stacks with Haste; Snipe adds no range. Preserve other independently approved mechanics.

Do not automatically convert hundreds of historical decisions in one pass. Use explicit migration coverage so partial progress cannot be mistaken for global consistency.

`docs/implementation/design-contract.json` provides a versioned handoff with the resolved design, field-to-clause links, a coverage summary, unresolved field pointers, canonical input paths and preserved legacy compatibility paths. Its schema and freshness are checked in CI. All family and policy schemas plus cross-file identity checks run on every resolver call. `PROGRESSION-TABLE.md` is generated by `tools/design/progression_docs.py` from the same resolver; its freshness regression runs in the main-push test suite. The former matrix is archived under `docs/history/`. The contract explicitly reports `runtimeExportable: false`; runtime identity mappings and runtime validation are not certified by this artifact.

## 10. Keep the system proportionate

The audited snapshot contains 207 tracked files, 89 source classes, 602 acquisition skill IDs and 2,684 extracted XML skill elements. Those are different coverage measures. They do not justify an external database or multiple services by themselves.

JSON in Git provides reviewable changes and existing tooling compatibility. Python can generate maps and resolved outputs deterministically. A local SQLite cache can be considered if measured query performance requires it; it should be rebuildable from the repository. A graph database or vector search should be justified by a concrete query problem and must never become the authority for approvals.

Measure success through working outcomes: small context packets, stale-index detection, complete provenance for migrated fields, zero unexplained semantic differences, and a shared change reflected in every affected view. Do not report a speculative token-savings percentage or call all historical findings current defects.

Historical checkpoint retained for provenance: the Archer pilot and initial resolver extraction were the first stages of this migration. Their old counts and open-work statements above the current continuation checkpoint have been superseded by the completion status and acceptance evidence recorded in this plan.
