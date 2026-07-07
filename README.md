# Linguistics Mastery Graph

Schema-first infrastructure for a linguistics mastery-learning graph.

The first spine is **CGEL Core**: a small graph of core English grammar concepts where mastery means being able to use distinctions on data, not merely recite definitions.

## What It Is

- `schema/node.schema.json`: schema for individual mastery nodes.
- `schema/graph.schema.json`: schema for graph/spine files.
- `data/cgel-core.json`: seed CGEL Core graph.
- `data/graph.json`: generated bundle for the browser UI.
- `scripts/validate.py`: validates schemas and graph integrity.
- `scripts/build_graph.py`: builds `data/graph.json` from graph/spine files.
- `scripts/quality.py`: checks source grounding, mastery tasks, and dangling relationships.
- `index.html`: static graph explorer.

## Design Commitments

- Linguistics mastery is diagnostic use: learners must apply distinctions to examples.
- Nodes include confusables, diagnostics, examples, and mastery tasks.
- Examples are marked as source-backed or constructed.
- Edges are typed; not every relation is a prerequisite.
- CGELBank and the lingputation registry provide the first serious source backbone.

## Workflow

```bash
python3 scripts/validate.py data/cgel-core.json schema/graph.schema.json
python3 scripts/build_graph.py data data/graph.json
python3 scripts/validate.py data/graph.json schema/graph.schema.json
python3 scripts/quality.py data/graph.json
```

Open `index.html` in a browser to inspect the graph. If local `fetch()` is blocked, run:

```bash
python3 -m http.server
```

Then open `http://localhost:8000/`.

## Status

Initial local scaffold. No learner accounts, spaced-repetition engine, or AI tutor yet.

