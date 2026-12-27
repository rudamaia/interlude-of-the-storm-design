# Design Atlas

Static GitHub Pages wiki, generated from the shared registries and approved overlays.
The primary view follows the owner's Project Diabo Docs screenshots: a centered base
class, chronological active/passive lanes and parallel first-job
branches. Deeper evolutions stay within their first-job column. Each reviewed class
also has a detailed ancestry timeline and physical-key bar.

Class stages mark the designed kit, not unconditional grants. C2 rank events project
the original source acquisition using the approved effective-level curve; exceptions,
rank gating and numerical balance are not inferred as playable implementation.
Unreviewed classes remain source-only.

## Owned icon assets

The owner confirmed ownership/purchase of the assets and directed reuse from the
imported Fineage project `rudamaia/l2moba`, not the obsolete L2Assets repository.
`assets/skill-map.json` is verified against `Skillgrp_Interlude.txt`;
`assets/gear-map.json` maps the approved item IDs through `Weapongrp_interlude.txt`
and `Armorgrp_interlude.txt`. Original PNGs from
`l2-unity/Assets/Resources/Data/SysTextures/Icon/` are stored as base64 transport
shards with source Git blob hashes. The build verifies and decodes them to static
PNG files. No Unity or third-party database requests are required by the wiki.
Custom composite skills without an original identity do not receive invented icons.

Preview:
```sh
python3 tools/design/build_wiki.py --output _site
node tools/design/test_wiki_ui.js
python3 -m http.server 8000 --directory _site
```

GitHub Pages builds and validates the site from main. Suggestions open a prefilled
GitHub issue for the user to review and submit (if Issues are enabled).

## Publication and numeric evidence

The build fingerprints HTML, CSS, JavaScript and the generated data, adds the
same content-version query to every script/style URL, shows the fingerprint in
the footer, and publishes version.txt. This avoids mixing assets from different
releases. A hard reload or a fresh URL query bypasses an older cached HTML page.

Timeline cards and skill pages use the rank tables and stat operations already
in Reference/fighter. They never treat raw source power as final damage or raw
cooldown as an approved MOBA value. Approved passive-conversion and fallback
magnitudes override original data in the timeline. Source-only eligibility does
not turn into an approved grant. Numeric tuning and gameplay validation remain
separate.

## Comparing builds

The class sidebar remains available. Each reviewed family can show all first-job
branches or isolate one branch with its descendants, while preserving the base
class. The default Skills & talents tab displays new and changed kit actions, natural passives and talent choices. The Skill timeline selector optionally reveals projected source rank progression; it does not change grants or numerical values. Equipment and Tattoos are separate tabs with the same hierarchy and match-level milestones. Talent alternatives are grouped as one mutually exclusive
choice per milestone. The skill bar provides the effective stage kit; timeline cards show new or changed entries, not duplicated transition summaries. Absence from a subsequent stage is reported as a record
difference, not an invented replacement or revocation rule.


## Compact progression and Tattoos

A branch begins with its class header, not a duplicated transition card. Neutral
panels use blue active and green passive lanes; passive summaries are compact
and full reference remains on the skill page. The weapon selector previews
tap variants by equipment, not by holding a key. Gear choices are visible at each grade gate in the Equipment tab. The Tattoos tab uses the approved slot/potency milestones and
the shared catalog derived from the cited C6 Hennas.xml and L2MOBA item tables.
The ten original Dye/Greater Dye PNGs are content-verified by Git blob SHA.
Only reviewed fighters' eight physical/INT-WIT pairs are included; no future
lineage eligibility is inferred. At level 10 use ordinary class permissions
with the approved Greater Dye remap. No Unity implementation.

Decision 294: Only occupied keys are shown in compact and detailed bars, including weapon filtering. Equipment eligibility resolves through the shared armor policy; historical acquisition rows are untouched. Shared adaptive armor mastery uses the class-specific eligible component(s).

All authored UI and canonical design data are English. The source-level projection is optional and disabled by default. Original source records remain unchanged.

Sprint (230) and Spirit Barrier (123) original 32×32 icons were restored from the indexed, verified Interlude cold archive, UModel Icon package exports. Their PNG SHA-256 values are e32dc25dba33b0d422202a01b96eb3c3f6c35cfb5d40272310cbeeddde40a80b and c1af4b51778b77a8fd230221641eeb16e9062c8cd4135949fb556f09ccca45b1 respectively. The wiki stores the corresponding Git blob identifiers.
