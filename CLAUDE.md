# CLAUDE.md

## Purpose

Local infrastructure for a linguistics mastery graph, beginning with CGEL Core.

## Role

Claude's role in this project is **Developer**. It can edit schemas, data, scripts, documentation, and the static UI. It should not fabricate linguistic data or learner-validation claims.

## Commands

```bash
python3 scripts/validate.py data/cgel-core.json schema/graph.schema.json
python3 scripts/build_graph.py data data/graph.json
python3 scripts/validate.py data/graph.json schema/graph.schema.json
python3 scripts/quality.py data/graph.json
```

## Non-Negotiables

- Mastery tasks must require use of distinctions, not just definition recall.
- Source-backed examples need source IDs.
- Constructed examples must be marked as constructed.
- Keep learner accounts, SRS, and AI tutoring out of the first scaffold.

