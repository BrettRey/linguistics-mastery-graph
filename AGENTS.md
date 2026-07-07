# Agent Guidance

## Role

Agents working here are developers for a local learning-graph tool. Keep changes focused on schemas, seed graph data, validation scripts, and the static explorer.

## Source Grounding

Do not invent empirical examples, statistics, citations, or validated learner outcomes. Constructed examples are allowed only when marked as `constructed`. Source-backed examples must cite a source ID in the graph's `sources` array.

## Validation

Run after graph, schema, or script changes:

```bash
python3 scripts/validate.py data/cgel-core.json schema/graph.schema.json
python3 scripts/build_graph.py data data/graph.json
python3 scripts/validate.py data/graph.json schema/graph.schema.json
python3 scripts/quality.py data/graph.json
```

## Edit Rules

- Keep typed relationships distinct: prerequisite, contrast, depends-on, applies-to, and source links do different work.
- Do not make a full course platform until the graph schema is stable.
- Do not add learner-data fields without a separate learner-evidence schema.
- Keep CGELBank claims scoped to the source-backed annotation system.

