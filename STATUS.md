# Linguistics Mastery Graph

**Status:** Public scaffold on GitHub
**Last Updated:** 2026-12-30

## Project Summary

Schema-first mastery graph for linguistics. The first spine is CGEL Core: category/function distinctions, phrase structure, core functions, and CGELBank as an applied annotation target.

## Current State

- [x] Project scaffold created.
- [x] Node and graph schemas drafted.
- [x] CGEL Core seed graph added.
- [x] Validator, builder, and quality scripts added.
- [x] Static graph explorer added.
- [x] Local git repository initialized.
- [x] Public repository decision made (public, 2026-12-30).
- [ ] GitHub Pages or hosted viewer decision made.
- [ ] Learner-state/SRS layer designed.
- [ ] First learner-facing mastery tasks piloted.

## Current Counts

- Nodes: 31
- Typed edges: 112
- Levels: foundation, core, intermediate, advanced
- Validation: `python3 scripts/validate.py data/cgel-core.json schema/graph.schema.json`; `python3 scripts/build_graph.py data data/graph.json`; `python3 scripts/validate.py data/graph.json schema/graph.schema.json`; `python3 scripts/quality.py data/graph.json`

## Next Actions

1. Add adjective/adverb nodes after the new grammaticality/variety foundation has been reviewed in the visual map.
2. Decide whether to host the viewer on GitHub Pages.
3. Add a learner evidence schema before building SRS or AI-tutor layers.
4. Connect selected mastery nodes to lingputation codebooks and English Constructionary entries.
