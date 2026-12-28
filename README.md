# Interlude of the Storm — Design Atlas

[Open the interactive design wiki](https://rudamaia.github.io/interlude-of-the-storm-design/).

This public repository hosts the generated Design Atlas. It is no longer the design source of truth. Authorized project contributors work in the private [Interlude of the Storm repository](https://github.com/rudamaia/interlude-of-the-storm), under `Design/`.

The private publisher validates and builds the selected design snapshot, then updates the generated `site/` tree. The public Pages workflow verifies and deploys that static output only. It does not require private repository access.

`site/publication.json` records the build version, an opaque input fingerprint and SHA-256 hashes of the published files. It does not contain private commit identifiers or credentials. Historical source revisions remain in Git history but are not active design instructions. Do not edit the generated site manually.
