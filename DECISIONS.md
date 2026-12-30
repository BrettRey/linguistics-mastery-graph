# Decisions

2026-07-07 -- Created the project as a schema-first learning graph rather than a course app. Reason: the durable asset is the concept/task/source graph; accounts, tutoring, and SRS can come later.

2026-07-07 -- Chose CGEL Core as the first spine. Reason: CGELBank, English Constructionary, and the lingputation codebook registry provide unusually good local infrastructure and source grounding.

2026-07-07 -- Defined mastery as diagnostic application rather than definition recall. Reason: linguistics concepts are learned by resolving contrasts and applying tests to data.

2026-07-07 -- Kept the first repository local rather than publishing immediately. Reason: the concept inventory and governance model should stabilize before the project is made public.

2026-07-07 -- Declined to add `function.predicator` as a separate seed node. Reason: this graph will treat the VP in simple clauses as bearing Head function rather than adding a specialized clause-only head function, and it should not encode CGEL's verbless-clause analysis as a seed assumption.

2026-07-07 -- Split learner sequencing from model dependence in relationship semantics. Reason: `prerequisites` should mark likely prior mastery, while `depends_on` should mark conceptual or representational support that need not be a separate learner gate.

2026-07-07 -- Added grammaticality, language variety, and standard variety to the foundation layer before broadening CGEL category inventory. Reason: CGEL Core should sit inside a variety-relative account of grammar and a grammaticality target that is distinct from raw acceptability, frequency, meaningfulness, and standardness.

2026-12-30 -- Published the repository on GitHub. Brett: new repositories default to public. This replaces the 2026-07-07 decision to keep it local.
