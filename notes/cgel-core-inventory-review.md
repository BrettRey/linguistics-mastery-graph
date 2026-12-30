# CGEL Core Inventory Review
Date: 2026-07-07
## Baseline
The current graph validates and the generated browser graph is in sync.

- Seed spine: `data/cgel-core.json`
  
- Nodes: 31
  
- Generated typed edges: 112
  
- Source records: 5
  
- Current emphasis: category/function distinctions, phrase categories, core functions, and CGELBank application.
  

Validation commands run:

```bash
python3 scripts/validate.py data/cgel-core.json schema/graph.schema.json
python3 scripts/build_graph.py data data/graph.json
python3 scripts/validate.py data/graph.json schema/graph.schema.json
python3 scripts/quality.py data/graph.json
```
## Main Findings
1. The graph has a strong category/function spine, but its clause wording should use `function.head` rather than adding `function.predicator`.

  Brett rejected a specialized Predicator node for this graph. The CGEL function hierarchy places Predicator under Head, but the graph should keep Head as the clause-relevant function and should not encode CGEL's verbless-clause analysis as a seed assumption.
  
2. The lexical category inventory is intentionally small, but the absence of `category.adjective` and `category.adverb` limits modifier/complement practice.
  
  `function.modifier` is already central, but learners cannot yet practice the common confusion between word category and modifier function with adjectives and adverbs. This can be deferred if the goal is a narrowly CGELBank-first scaffold, but it should be marked as a near-term gap.
  
3. The graph uses `prerequisites` heavily and does not yet use `depends_on`.
  
  This is acceptable for a seed graph, but it weakens one of the project's design commitments: typed relationships should do different work. Some current prerequisites are pedagogical order, while others are definitional or representational dependencies. A later pass should split those.
  
4. `related_codebooks` is useful metadata, but `codebook_for` is currently an unused edge type.
  
  The schema allows `codebook_for`, but `scripts/build_graph.py` does not generate those edges, and the current codebook IDs are not graph node IDs. This is not a validation bug, but it is an unfinished modeling choice.
  
5. Several examples are constructed, which is fine, but source-backed examples are concentrated in `eat apples` and `some children`.
  
  That is a practical setup choice. Before public release, the graph should either add more source-backed examples with precise source locators or keep constructed examples clearly marked, as it currently does.
  
## Recommended First Patch
Make a narrow graph-hardening patch:

1. Revise `phrase.vp`, `phrase.clause`, `function.head`, and `function.subject` so they consistently treat the VP in simple clauses as bearing Head function.

2. Add `phrase.clause` to `function.head.applies_to`.

3. Avoid adding `function.predicator`.

4. Rebuild `data/graph.json`.

5. Run the full validation pipeline.

This patch is small, conceptually central, and does not require a schema change.
## Defer
- Do not add learner state, SRS, accounts, or tutor behavior yet.
  
- Do not broaden into a course platform.
  
- Do not add empirical outcome claims.
  
- Do not add many CGEL category nodes until the relation semantics are stable.
  
## Open Decisions
1. Should adjective/adverb be added in the next graph patch, or deferred until after the relation-type cleanup?
  
2. Should codebooks become first-class graph artifacts so `codebook_for` edges can be generated?
  
3. Decided: `depends_on` means model dependence. It marks conceptual or representational support that need not be treated as a separate learner-sequencing gate.
