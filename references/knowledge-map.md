# Evidence graph

Use the supplied collection first. For a topic without evidence, follow [literature search](literature-search.md) within the allowed scope. If nothing is accessible, return a proposed search and keep hypothetical nodes distinct.

1. Give each study, version, concept, mechanism, dataset, population, metric, finding and question a stable ID. Preserve earlier IDs on update. Merge aliases only after checking what the terms mean. Keep versions linked to the same underlying study.
2. Record edges as subject, relation, object, evidence locator and scope. Useful relations include cites, uses, tests, supports, contradicts, replicates, extends and leaves unresolved. Distinguish the authors' observations from your inference.
3. Normalize units and directions. Before declaring a conflict, check whether conditions, sample, outcome definitions or time windows differ. Distinguish direct replication from reuse of one dataset.
4. Return the few paths that matter to the user's question, followed by conflicts, missing links, isolated topics and what to check next. A missing edge is a question about the collection. It cannot establish a research gap.

Example for a fictional collection

| Subject | Relation | Object | Evidence | Scope |
|---|---|---|---|---|
| Study A | uses | multiplicative interval update | A, p. 7 | French vocabulary |
| Study B | tests | error-driven scheduling | B, abstract | formula unavailable |

Capture useful triples as evidence notes when a journal is active. If the user asks for gaps, pass the unresolved edges and source IDs to [gap analysis](gap-analysis.md).
