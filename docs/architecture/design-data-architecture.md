# Design data architecture and migration plan

**Date:** 21 December 2026. **Scope:** design documentation and its tooling, not Unity implementation. **Status:** design-side migration complete. All family overlays have versioned structural schemas, resolver consumers use shared output, the current progression matrix and wiki views are generated from that resolver, and the implementation contract records mapped authority and explicit gaps. Runtime implementation mapping and validation remain outside this repository. This document creates no new gameplay approval and does not ratify historical proposals.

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

```mermaid
flowchart TD
  E["Pinned source evidence"] --> R["Shared design resolver"]
  A["Approval clauses and scopes"] --> D["Canonical design records"]
  D --> R
  R --> W["Wiki and current documentation"]
  R --> I["Agent queries and impact maps"]
  R --> X["Implementation contract"]
```

This diagram is the target. Today `build_wiki.py` performs much of the resolution itself, and the new navigation index locates existing records rather than implementing this resolver.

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

### Migration completion record — 22 December 2026

The family migration now has 108 validated approval clauses over 128 canonical targets. They project 2,231 of 2,235 resolved class fields (including five typed talent-offer pointers) across all 89 classes (99.8%): only four active slot identity pointers remain unmapped, all on the Dark Fighter starter. Decisions 2, 5, 6, 7, 9, 10, 14, delegated third-job decisions 17–19 and 25 project their exact Human Fighter fields. Decision 94 projects the delegated Dark Fighter descendant kits and natural passives; the four starter action identities remain explicitly unmapped under decision 239 until Human binding reconciliation. decision 303 projects Rapid Shot's natural passive identity only to its source-eligible classes. New projections cover approved Warlord Polearm Mastery, Knight Shield Mastery and Focus Mind, class-gated Reflect Damage and Judgment talent identities, and explicit Knight, Rogue, Archer, Bladedancer and Spectral Dancer offers. The generated coverage contract distinguishes missing projection from missing or rejected approval. The resolver now carries Esprit offers with tier and inherited-from lineage, so the Adventurer offer at tier 25 is directly projectable and selectable by the non-wiki class query. A versioned schema and cross-file reference validator now cover Elf class overlays and song groups under decisions 296/297.

Stage 3 is complete for the current resolved model. The coverage generator accounts for 2,231 of 2,235 class-field projections and explicitly ties all four remaining pointers to decision 239's unresolved Human binding reconciliation. Source-only candidates in other family records remain evidence and do not enter resolved playable grants. Schema and cross-reference checks cover all family and policy records; approval clauses retain exact decision, target, output and scope links. The reverse semantic impact map is navigational authority evidence, not a runtime dependency graph. Stage 5's versioned contract includes all 89 resolved classes, canonical input paths, clause references, compatibility paths and unresolved pointers. Runtime IDs and runtime validation remain outside the design contract, so runtime export remains false. Resolver parity and existing gameplay decisions are preserved.

## 10. Keep the system proportionate

The audited snapshot contains 207 tracked files, 89 source classes, 602 acquisition skill IDs and 2,684 extracted XML skill elements. Those are different coverage measures. They do not justify an external database or multiple services by themselves.

JSON in Git provides reviewable changes and existing tooling compatibility. Python can generate maps and resolved outputs deterministically. A local SQLite cache can be considered if measured query performance requires it; it should be rebuildable from the repository. A graph database or vector search should be justified by a concrete query problem and must never become the authority for approvals.

Measure success through working outcomes: small context packets, stale-index detection, complete provenance for migrated fields, zero unexplained semantic differences, and a shared change reflected in every affected view. Do not report a speculative token-savings percentage or call all historical findings current defects.

Historical checkpoint retained for provenance: the Archer pilot and initial resolver extraction were the first stages of this migration. Their old counts and open-work statements above the current continuation checkpoint have been superseded by the completion status and acceptance evidence recorded in this plan.
