# Design data architecture and migration plan

**Date:** 21 December 2026. **Scope:** design documentation and its tooling, not Unity implementation. **Status:** migration in progress; navigation, resolver extraction and a versioned non-runtime implementation handoff are implemented, while approval coverage and legacy-input normalization remain open. This document creates no new gameplay approval and does not ratify historical proposals.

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

Each index build must be reproducible from declared inputs, including the generator. A pull-request validation workflow runs the repository design checks and wiki build without publishing; the Pages workflow remains responsible for main-branch deployment. Store fingerprints without a changing timestamp or a self-referential final commit hash. Detect changed, added and removed inputs. A stale index should fail `--check` and queries rather than silently deliver outdated context. Use commit-pinned reads in connector-only sessions.

Use file paths and JSON Pointers for precise JSON locations. JSON Pointer is defined by [RFC 6901](https://www.rfc-editor.org/rfc/rfc6901). Markdown heading/line locators are tied to the input fingerprint and are navigation evidence, not durable clause identities.

The class query reports which effective fields have a migrated clause projection and lists the unmapped pointers without inferring an approval state. `tools/design/approval_coverage.py` regenerates the repository-wide per-class coverage map and CI checks it for freshness. The target context response should distinguish: current resolved facts, supporting approvals, original evidence, historical alternatives, unresolved items and likely affected consumers. Bound the default output; provide more detail explicitly. For an ambiguous request, expose the ambiguity instead of picking a skill by name.

## 7. Maintenance protocol for agents

**At entry:** read the short contract, pin the repository revision, check index freshness and query the task's entities. Read only the relevant current records and their evidence. The old mandatory multi-document startup is replaced with this targeted route.

**Before editing:** identify the owning record, applicable authorizations and affected scope. Reuse existing approvals. Distinguish routine synchronization from a new design choice requiring the owner. Never infer approval from a generated summary.

**When editing:** change the owning design record once, preserve original evidence and explicitly record any approved supersession. Avoid adding a second current value to a handoff, class prose and wiki code. Update explanatory text by reference or generation.

**Before publication:** regenerate derived artifacts, inspect the semantic diff, run validation and commit coherent changes together through the GitHub connector. Check the expected branch head before updating the ref. If another agent changed the relevant inputs, reconcile and rerun the affected validations; do not overwrite its work.

For parallel work, assign ownership by entity or file and keep a single integration step. Shared files such as global rules and approval clauses need a single writer per change. A task's working revision and touched entities belong in operational metadata, not game definitions.

Automatic maintenance means **agents regenerate and CI verifies on changes**. It does not require a scheduled agent repeatedly rewriting the repository. CI should report stale output and semantic conflicts; it should not invent approvals or endlessly commit its own generated files.

## 8. Validation gates

| Gate | Must reject | Current delivery / remaining work |
|---|---|---|
| Shape and units | Missing required fields, invalid enum/type, ambiguous units | Versioned schemas now validate approval clauses, class hierarchy, source acquisitions and both legacy class rosters; heterogeneous family overlays still need normalized schemas. |
| Identity and references | Unknown source/class IDs, broken pointers, duplicate identities, cyclic ancestry | Existing source checks plus navigation checks; complete clause-reference validation pending. |
| Approval and scope | Source-only grant, unjustified supersession, delegated scope overreach | Existing targeted checks; generalized field-level enforcement pending. |
| Shared behavior | Incorrect talent gate, illegal class grant, binding collision, duplicated evolving skill | Existing tests preserved; expand around each migrated family. |
| Interactions | Duplicate exact pairs, unknown IDs, simultaneous suppression and stacking | Implemented for the current suppression policy. |
| Projection consistency | Resolved passive hidden by historical audit status, obsolete family rules in UI | Confirmed defects fixed with positive and negative UI regression cases. |
| Freshness | Old index after input or generator change | Implemented by the generated navigation index and CI check. |
| Export readiness | Unresolved approvals, units or MOBA acquisition mapped as if complete | No certified runtime export exists yet; define and enforce this gate before creating one. |

Use [JSON Schema](https://json-schema.org/understanding-json-schema/reference/object) for structural validation of normalized records, including required fields and controlled properties. Approval clauses use `Shared/approval-clauses/schema.json`; the class hierarchy, source acquisitions and both reviewed legacy rosters use schemas under `Shared/schemas/`. The resolver checks class IDs, parent identity and source skill references across these inputs. Schema validation alone cannot prove that an owner approved a gameplay change; semantic approval and inheritance checks remain explicit code.

## 9. Migration sequence and acceptance criteria

| Stage | Deliverable | Completion criterion |
|---|---|---|
| 0 — Navigation and verified repairs | Short entry point, authority map, generated index, stale check, fixed current contradictions | Existing design tests and new regressions pass; an agent can locate a skill/class/decision without reading the complete handoff. |
| 1 — Archer pilot | Typed records and explicit clauses for shared progression and decisions 299–303 | All six Archer descendants agree across class, skill and talent views; no unapproved grants; every changed field has evidence. |
| 2 — Shared resolver | Extract current composition into a reusable module | Wiki and query consumers receive the same resolved records; no new design decisions in renderers; semantic parity except documented fixes. |
| 3 — Family-by-family migration | Migrate remaining approved shared talents, class overrides and interactions | Each migrated scope has validated authority and coverage; unmigrated source-only areas remain explicit. |
| 4 — Generated current documentation | Current class sheets, progression and explanations from resolved design | A gameplay fact is edited once; historical narrative cannot masquerade as the current view. Stable legacy paths are preserved. |
| 5 — Implementation handoff | Versioned design contract, manifest, unresolved list and compatibility mapping | The separate implementation agent can identify exactly what is approved, mapped and exportable. Runtime validation is recorded separately. |

The Archer pilot must include positive and negative cases: Power Shot evolves into Double Shot; Lethal Shot is third-class only; tap/hold cooldowns are independent; Spirit remains natural on all six descendants; Blessing is absent from Dark Elf Archers; Hawk Eye remains selected; Rapid Shot stacks with Haste; Snipe adds no range. Preserve other independently approved mechanics.

Do not automatically convert hundreds of historical decisions in one pass. Use explicit migration coverage so partial progress cannot be mistaken for global consistency.

`docs/implementation/design-contract.json` now provides a versioned handoff with the resolved design, field-to-clause links, a coverage summary, unresolved field pointers, canonical input paths and preserved legacy compatibility paths. Its schema and freshness are checked in CI. Hierarchy, acquisition, roster, scoped Knight overlay and Fighter talent-reconciliation schemas and cross-file identity checks run on every resolver call. It explicitly reports `runtimeExportable: false`; remaining authority projections, schemas for other family-specific legacy overlays, runtime identity mappings and runtime validation are not certified by this artifact.

### Current continuation checkpoint — 22 December 2026

The family migration now has 108 validated approval clauses over 128 canonical targets. They project 2,231 of 2,235 resolved class fields (including five typed talent-offer pointers) across all 89 classes (99.8%): only four active slot identity pointers remain unmapped, all on the Dark Fighter starter. Decisions 2, 5, 6, 7, 9, 10, 14, delegated third-job decisions 17–19 and 25 project their exact Human Fighter fields. Decision 94 projects the delegated Dark Fighter descendant kits and natural passives; the four starter action identities remain explicitly unmapped under decision 239 until Human binding reconciliation. decision 303 projects Rapid Shot's natural passive identity only to its source-eligible classes. New projections cover approved Warlord Polearm Mastery, Knight Shield Mastery and Focus Mind, class-gated Reflect Damage and Judgment talent identities, and explicit Knight, Rogue, Archer, Bladedancer and Spectral Dancer offers. The generated coverage contract distinguishes missing projection from missing or rejected approval. The resolver now carries Esprit offers with tier and inherited-from lineage, so the Adventurer offer at tier 25 is directly projectable and selectable by the non-wiki class query. A versioned schema and cross-file reference validator now cover Elf class overlays and song groups under decisions 296/297.

Stage 3 is not complete. Remaining source-only fields need a decision-scoped authority projection before they can be claimed as migrated; most heterogeneous family overlays still lack normalized schemas (Focus Mind, Majesty, Sanctuary, Dark Avenger Lionheart and Fighter talent reconciliation have scoped schemas), general field-level authority enforcement remains targeted, and a reverse semantic impact map now links clauses to resolved class fields, while all class-field outputs in the clause map are projected and the map is not a runtime dependency graph. Stage 5 has a versioned non-runtime design contract with all 89 resolved classes, canonical input paths, clause references and unresolved pointers. Runtime ID mappings and runtime validation are still outside that contract, so runtime export remains false. The full Stage 3 acceptance gate is zero unexplained differences for each migrated scope, with the existing 89-class resolver parity preserved.

## 10. Keep the system proportionate

The audited snapshot contains 207 tracked files, 89 source classes, 602 acquisition skill IDs and 2,684 extracted XML skill elements. Those are different coverage measures. They do not justify an external database or multiple services by themselves.

JSON in Git provides reviewable changes and existing tooling compatibility. Python can generate maps and resolved outputs deterministically. A local SQLite cache can be considered if measured query performance requires it; it should be rebuildable from the repository. A graph database or vector search should be justified by a concrete query problem and must never become the authority for approvals.

Measure success through working outcomes: small context packets, stale-index detection, complete provenance for migrated fields, zero unexplained semantic differences, and a shared change reflected in every affected view. Do not report a speculative token-savings percentage or call all historical findings current defects.

The Archer pilot is complete. A first shared resolver extraction now lives in `tools/design/design_resolver.py` and the wiki consumes it. Before the latest approved slot correction, the extracted resolver preserved the prior 89-class output exactly. It now applies decision 193 as an intentional resolved-design correction: Deflect Arrow appears on the auxiliary bar only for the five Human Knight classes covered by the approval, with its selected-ancestor talent gate. Shared Archer composition is isolated behind `apply_shared_archer_design(...)`; a second non-wiki class query consumes the same resolved records with parity tested across all 89 classes. Sixty-five validated clause projections over 73 targets cover decision 149 natural passive inheritance for the 16 Human Fighter descendants, decisions 239 and 241 natural passive and talent grants for Dark Fighter/Palus Knight, decision 280 natural Guard Stance/Shield Fortress conversion, approved active slots under decisions 14, 15, 24, 26, 34, 182, 187, 218, 226–227, 240, 242, 244–246, 252, 277, 293 and 298, Archer decisions 299–303 and Attack Aura/Defense Aura under decisions 202, 203, 292 and 303, selected Reflect Damage under decision 190, Focus Chance active/input decisions 191/275, selected Deflect Arrow active buff decision 193, global talent rules 232/234, Accuracy/Vicious Stance offers and tier migrations 279/285–290, build-conditioned Judgment/Esprit effects 194/195/196/291, the Power Break owner correction associated with decision 278, global Symbol exclusion under owner direction 298, global no-range amplification 267, armor eligibility 294, delegated Elf progression 296, Elf song groups under decision 297, Snipe no-extra-range 273 and shared insufficient-MP handling under decision 304 and global Tap/Hold cooldown interactions under decision 254. The generated map reports 2,036/2,235 resolved fields projected (91.3%); 77 natural, 78 slot and 39 talent pointers remain unmapped. The validator checks decision headings, JSON Pointers, scope and overlapping fields. Clauses declare `resolvedOutputs` by source skill ID or a typed resolved class field and an allowed JSON Pointer pattern. Class queries attach a clause only when class scope, optional source identity and output pointer all match. `class_query(..., selected_talent_ids=[...])` validates selected talent IDs against the class ancestry and materializes Judgment, Esprit and Snipe/Archery range effects only when selected; absent build selection is reported as `not_supplied`. Global class constraints expose Wisdom/Health exclusions, registered talent-family uniqueness, Power Break/Symbol exclusions and no-range amplification with query provenance; class armor values now carry decision 294 provenance. Hawk Eye decisions 192/275 are not projected onto current active slots because decision 302 makes the selected effect passive and supersedes the old slot assignment. These are validated projections, not complete field-level authority proof. Stage 2 extraction is complete for the current class records: the wiki and non-wiki query consume the same resolved output, and parity holds across all 89 classes apart from documented corrections. The resolver still composes heterogeneous legacy inputs, and clause coverage remains partial; those are Stage 3 migration work. Preserve the 89-class parity and existing gameplay decisions.
