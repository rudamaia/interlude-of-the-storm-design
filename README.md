# Interlude of the Storm

Design source of truth for a class-based MOBA. [Open the interactive design wiki](https://rudamaia.github.io/interlude-of-the-storm-design/).

**Agent entry:** [Start here](docs/maintenance/START-HERE.md). Query the generated navigation index for a skill, class or decision, then follow its evidence and scoped approvals. [Architecture and migration plan](docs/architecture/design-data-architecture.md) · [Consistency audit](docs/architecture/2026-12-21-consistency-audit.md).

## Where to find things

| Purpose | Location |
|---|---|
| Current rules and class families | [Shared](Shared/README.md) |
| Fighter design | [Elf](docs/design/elven-fighter.md) · [Human](docs/design/human-fighter.md) · [Dark](docs/design/dark-fighter.md) |
| Self-buffs and suppression | [Shared family policy](docs/design/self-buff-families.md) |
| Global principles | [Design principles](docs/design/principles.md) |
| Current progression | [Progression matrix](PROGRESSION-TABLE.md) — generated from the shared resolver; historical snapshot preserved under `docs/history/` |
| Owner decisions | [Decision log](docs/history/decisions.md) |
| Balance and research | [Backlog](docs/balance/backlog.md) · [Reference](Reference/README.md) |
| Agent navigation and file migration | [Start here](docs/maintenance/START-HERE.md) · [authority map](docs/maintenance/authority-map.json) · [path map](docs/maintenance/path-map.json) |
| Historical continuation snapshots | [Handoff history](docs/maintenance/handoff.md) |
| Validation and site build | [tools/design](tools/design/README.md) · [wiki](wiki/README.md) |

**Design only.** Source availability across 89 classes is not approval; 38 Human, Dark Elf and Elf Fighter class records are reviewed but not certified playable. The implementation agent owns the separate Unity checkout. No runtime implementation or generated playable export is part of this repository's latest work.

**Workflow:** `main` only. Work and publish directly on `main`; do not create project branches or pull requests. See [the workflow decision](docs/maintenance/START-HERE.md#project-workflow-decision).
