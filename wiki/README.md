# Design Atlas

Static GitHub Pages wiki. Built from the same shared registry, class hierarchy, roster
records, reconciliation overlays and self-buff policy as the design repository. No copied
skill definitions per class; class references use IDs. The source-only view explicitly
does not grant playable skills.

The current class bar is a **legacy-reference projection with explicit overlays**, not a
runtime export. Review class design, numerical tuning, acquisition and bindings before
implementation. The exact requested visual reference (Project-Diabo-docs) was unavailable,
so the wiki uses an original dark technical documentation layout.

Preview:
```sh
python3 tools/design/build_wiki.py --output _site
python3 -m http.server 8000 --directory _site
```

GitHub Pages workflow builds and validates the site from main. Suggestions open a
prefilled GitHub issue for the user to review and submit (if Issues are enabled).
