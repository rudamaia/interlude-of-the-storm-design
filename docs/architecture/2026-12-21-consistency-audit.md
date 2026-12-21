# Design consistency audit — 21 December 2026

**Audited baseline:** `ff2de65e5bef2357c63cdbff1fc2228feb00e73b` in `rudamaia/interlude-of-the-storm-design`. All baseline line references below refer to that immutable revision. This is architecture and consistency maintenance, not a new gameplay decision.

## Executive finding

The repository has reproducible original evidence and useful design tests, but effective authority is distributed across JSON overlays, historical prose and wiki code. A green test suite did not guarantee agreement between resolved class data and the user-facing view. Adding a manually written index alone would create another document that could drift.

The recommended response is a generated navigation layer now, followed by explicit approval clauses and a shared design resolver. See the [architecture and migration plan](design-data-architecture.md).

## Baseline scope and verification

| Measure | Baseline | Meaning |
|---|---:|---|
| Tracked files | 207 | Repository file inventory, not design completeness |
| Source classes | 89 | Original hierarchy coverage |
| Acquisition skill IDs | 602 | Source acquisition registry, not every extracted XML skill |
| Extracted XML skill elements | 2,684 across 34 files | Complete pinned extraction scope, including non-playable/source-only evidence |
| Wiki reviewed classes | 38 | Design-view coverage, not runtime certification |
| Legacy roster classes in registry audit | 27 | A narrower historical audit scope |
| Mandatory startup document bytes | 829,701 | Sum of the seven documents required by the old AGENTS opening |
| Historical handoff length | 912 lines / 175,978 bytes | Accumulated snapshots with competing “current” labels |
| Python baseline tests | 117 passing | Existing suite before the consistency fixes |

The shared registry, reconciliation, review and self-buff checks passed. The wiki built and existing JavaScript UI checks passed. An additional presentation probe still reproduced the missing-passive and obsolete-stacking defects below.

Index construction also distinguishes 2,684 extracted occurrences from 2,683 unique source skill IDs: original ID 4457 has two differing records in the same source shard. Both locators are preserved. Historical decision lookup finds 285 numbered IDs in the primary decision log and 12 additional explicitly labeled sections in the Human Fighter document. Missing primary entries are not fabricated and supplementary evidence is labeled with its actual path.

**Do not turn old findings into a false backlog:** the registry audit's 53 legacy findings consist of 44 policy conflicts, six ancestry cases and three repeated-talent cases. The reconciliation audit records all 53 as reconciled and zero pending talent reviews. They are historical migration evidence.

## Confirmed current inconsistencies and delivered fixes

| Finding at baseline | Evidence | Fix in this change |
|---|---|---|
| Rapid Shot is described as both suppressed by Haste and stacking with it in one JSON file | `Shared/rogue-design.json:95` versus `998–1007` and owner correction 303 | Align the summary with the approved original +8/+12% natural passive and Haste stacking. |
| Correct natural-passive data is hidden in the class view | `build_wiki.py:310–334` resolves 415/416 as natural; `wiki/app.js:306` filters every global historical fallback ID | Filter by the class's resolved fallback membership. Spirit and eligible Blessing remain visible as natural passives. |
| A historical source-only audit label overrides later approval on skill pages | Historical fallback entries for 415/416 remain in the policy while Archer decisions 300/301 grant natural design | Use resolved class membership and later-conversion metadata for current display, preserving historical audit evidence. |
| Wiki claims blanket family suppression and strongest-fallback selection | `wiki/app.js:309,332–333` versus the exact-pair policy and reference resolver | Render the approved suppression and stacking pairs directly from the policy; leave other interactions under review. |
| Historical descriptions appear as generic reference descriptions | `HumanFighter/skills.tsv:70` adds Snipe range and `:82` shares Hamstring/Stunning cooldown; current scoped rules differ | Label and collapse legacy descriptions as historical evidence with current-design precedence. Preserve the TSV bytes. |

Before correction, a rendered Hawkeye probe showed 303/415/416 in resolved natural data but only 303 visible in the Natural passives section. Skill 415 displayed no approved grant. These were presentation inconsistencies, not missing source data or newly requested game mechanics.

The UI regressions cover all six Archer descendants, Blessing's exclusion from Phantom Ranger/Ghost Sentinel, approved rank values, source-only negative cases, selected-passive uncertainty, exact pairs and historical-description disclosure.

## Architectural defects and status

### 1. Excessive and stale startup context

`AGENTS.md:3` required the full decisions, principles, handoff, Human Fighter, Dark Fighter, progression and balance backlog documents. `handoff.md:7` still advertised a current decision-292 checkpoint while post-303 corrections appeared near the end.

**Delivered:** a short `START-HERE.md`, explicit routing and a generated context index. The old handoff remains historical evidence. Routine agent startup reads the task's relevant records instead of all seven documents.

### 2. Resolution is coupled to the wiki

`tools/design/build_wiki.py:64–343` combines legacy rosters, Shared overlays and hardcoded corrections. Examples include War Cry/Reflect Damage at `208–224` and Archer conversions at `294–335`.

**Remaining:** extract a common resolver with field provenance and semantic parity checks. The current navigation tool does not claim to replace it.

### 3. Approval references are not a full authority model

`shared_registry.py:63–82` validates policy reference shape and scope; its positive-integer decision check does not establish that the referenced decision actually authorized the field being consumed. The post-303 restoration documents a real prior overextension of delegated decision 292.

**Remaining:** migrate field-level clauses, approval origin, delegation scope and explicit supersession. Neither decision order nor a discovered ID occurrence is sufficient.

### 4. Exact interactions were duplicated in JSON and Python

At baseline the JSON policy contains exact suppression pairs, and `self_buff_policy.py:43–56` independently hardcodes the same set. The values agreed, but future changes could diverge.

**Delivered:** the reference resolver reads the owning policy. Validation rejects unknown or invalid source IDs, duplicate pairs, missing exact-provider enforcement and a pair classified as both suppressed and stacked. Isolated in-memory mutation tests prove that the resolver reads the policy; no approved interaction was changed.

### 5. Coverage and status are heterogeneous

Source inventories, reviewed overrides, proposals, legacy inputs and implementation readiness coexist under different fields such as `decision`, `approvedDecision`, `status` and `state`. The complete C6 extraction and the older fighter source-stat projection have different coverage; for example, the wiki source-stat projection does not itself expose 303/415/416 numeric records.

**Delivered:** routing explicitly distinguishes evidence, mixed design records, legacy inputs, history and projections; source queries lead to the original shards. **Remaining:** normalized contracts, separate readiness axes and a complete semantic dependency graph.

## Foundation delivered

- Generated ID-based navigation with bounded skill, class, decision and impact queries.
- Input/generator fingerprints and stale-output detection; generated indexes cannot silently outlive their inputs.
- A field-aware editing map and short routine startup contract.
- The concrete data/UI corrections above and policy-driven exact-pair resolution.
- A staged migration plan with Archer acceptance cases and implementation-export boundaries.

The navigation index is a disposable cache of locators. Its impact output is conservative discovery, not proof that every semantic consumer has been enumerated. It does not automatically approve, balance or grant skills.

## Validation and publication

Final local validation passed: **138 Python tests**, shared registry/reconciliation/review checks, self-buff validation, generated-index freshness, wiki generation and all JavaScript UI assertions. Real CLI lookups for skills 99 and 416, class 92, decision 303 and the Rogue design's impact returned valid bounded JSON. The skill-99 navigation response was 2,523 bytes; this measures a locator packet, not the size of all evidence an agent might still need to read. New architecture-document links resolve.

Run the complete commands in `tools/design/README.md` after regenerating the navigation index. Python tests, all shared checks, the self-buff validator, wiki build, JavaScript UI tests and index freshness are separate checks. The GitHub Pages workflow verifies and publishes pushes to main; ordinary updates do not need a manual dispatch.

The publication commit and actual workflow result are reported in the accompanying delivery message rather than embedded into files produced by that same commit. The design repository remains separate from Unity and no certified playable export is created by this maintenance work.
