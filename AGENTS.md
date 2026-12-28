# Interlude design wiki publisher

This public repository is a publication target only. The canonical game and design are maintained in the private Interlude of the Storm repository under `Design/`; authorized project agents must use that source, not this repository or its historical commits, for design work.

- Do not edit gameplay rules, source tables, Unity assets, generated data, or the contents of `site/` by hand here.
- The authorized private CoreWerk publisher validates the canonical design, builds the wiki, verifies the static artifact and publishes only that artifact. This repository's Pages workflow verifies and deploys `site/`; it never checks out the private game.
- Never add private source, credentials, logs, dependency caches or build workspaces to this public repository. Keep the static publication allowlist and hash verification intact.
- Publication infrastructure changes require scoped review. Preserve Git history; do not force-push or rewrite older source history. Report actual workflow and Pages deployment evidence; do not claim successful publication from a commit alone.
