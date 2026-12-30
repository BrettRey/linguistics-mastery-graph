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
- `index.html`: static graph explorer with a level-lane visual map.

## Design Commitments

- Linguistics mastery is diagnostic use: learners must apply distinctions to examples.
- Nodes include confusables, diagnostics, examples, and mastery tasks.
- Examples are marked as source-backed or constructed.
- Edges are typed; not every relation is a prerequisite.
- CGELBank and the lingputation registry provide the first serious source backbone.

## Relationship Semantics

- `prerequisites`: learner sequencing. Use this when a learner should normally master the source node before attempting the target node.
- `depends_on`: model dependence. Use this when a node is formulated in terms of another node, but the related node is not a separate sequencing gate.
- `confusables`: diagnostic contrast. Use this for labels or analyses learners are likely to confuse; generated edges are symmetric.
- `applies_to`: application scope. Use this when a function, method, or analysis applies to a target domain or structure.
- `related_codebooks`: external codebook metadata. This does not generate graph edges until codebooks become first-class graph nodes.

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
