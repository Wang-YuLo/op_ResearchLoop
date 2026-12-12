# Novelty audit

- **Test a claim.** Split novelty of the mechanism, first application, first comparison, and missing validation into separate claims. Define what earlier evidence would falsify each one. A shortage of studies, contradictory results, weak replication, and absence of work require different evidence.
- **Update an audit.** Preserve the old claim, cutoff, evidence, and decision. Rerun affected queries for newly published papers and overlooked older work. Explain what changed. Recheck after new terminology, method changes, or a major counterexample.

State the cutoff, sources, languages, population or domain, inclusion criteria, and essential features. Clarify only ambiguities that would materially change the decision. Record a narrower claim separately if the original fails.

For `audit`, `challenge` and `update`, use [literature search](literature-search.md) when retrieval is needed. For a supplied collection, inspect the actual evidence within its boundaries. For `challenge` start with the strongest plausible earlier equivalent or rival explanation. State which part of the claim would survive it. For `update` show the original and revised decision, changed conditions and sources.

## Compare mechanisms

For every close candidate, record the title, year, stable link or local ID, access depth, and page, section, or abstract passage. Mark each essential condition as met, contradicted, or unknown. Compare objectives, assumptions, state, update equations, information flow, outputs, setting, and boundary cases. Normalize notation and units. A few matching outputs alone cannot establish equivalence.

One credible source meeting all necessary conditions can overturn a first-use claim. Two separate papers covering different components do not establish a prior combination. An abstract may settle a claim only when it explicitly covers every required fact. Missing details remain unknown. Never invent a citation or infer full-text access from a snippet.

For `compare`, report a row per condition with evidence on each side. Try an input or boundary case where the mechanisms diverge, or show the symbolic mapping when they coincide. Label any untested prediction. An equivalence comparison alone makes no priority claim. Stop here unless a novelty verdict is requested.

## Coverage and verdict

Use the highest justified cumulative grade for each claim. These are internal coverage labels, not probabilities.

| Grade | Minimum evidence |
|---|---|
| G0 | No completed search or reviewed material |
| G1 | Material reviewed or a completed search, including a genuine zero-result query |
| G2 | Distinct completed searches for alternate terms and semantic reformulations |
| G3 | Two complementary sources, reviewed seeds, both citation directions, recorded screening and deduplication |
| G4 | All seven routes, a feature comparison, coverage review, and stopping rationale |
| G5 | A reproducible systematic review protocol, full screening log, and documented independent review with disagreements addressed |

Use the first applicable verdict below. Independent review requires an actual separate reviewer. Rereading, role switching, and running the checker do not qualify.

1. **REFUTED** — Direct evidence overturns the claim, even at G1.
2. **UNRESOLVED** — A potential match or material coverage blocker could change the decision.
3. **UNASSESSED** — G0 with no evidence to assess.
4. **LIMITED** — G1 or G2. Describe only what was visible.
5. **CANDIDATE** — G3 or G4. Describe the potential gap and the closest prior work.
6. **SUPPORTED_IN_SCOPE** — G5. Limit the conclusion to the documented scope and cutoff.

Lead with the strongest evidence and its effect on the claim. For each claim, give the verdict, grade, closest prior work, remaining contribution, and defensible wording. Include the search log, limits, stopping reason, and the next check most likely to change the decision. Keep brief answers concise without dropping scope or uncertainty. Never certify worldwide priority.

For a full audit or machine-readable output, use one JSON record per claim. Use the helper at `scripts/check_audit.py` under the skill root if Python is available. Resolve contradictions against the original evidence. Otherwise apply the same rules manually and disclose that automated checking was skipped. A journal audit event must pass the same check.

## JSON records

The optional checker uses Python 3.9+ and the standard library. From the skill root, the first command is ready to run. Replace the boxed path in the second.

```sh
python scripts/check_audit.py --template
```

Check a record with `python scripts/check_audit.py check` **⟦path to the completed JSON record⟧**.

The first command prints a blank record. Save it as UTF-8 JSON and fill it in, or ask the skill to save a completed claim audit as `audit.json`. The second command checks a completed record. Use the full path if the record is elsewhere.

Fill in the original claim, scope, stopping reason, grade, and verdict. Use empty arrays for missing entries. Leave undocumented evidence fields empty.

| Field | What belongs there |
|---|---|
| searches | Actual queries and local reviews. Keep proposed queries separate. |
| candidates | One entry per close paper with a source, passage, and feature comparison. |
| blockers | Unresolved issues that could change the verdict. |
| documentation.coverage | Source diversity, screening counts, and deduplication log. |
| documentation.comparison | Feature comparison and check against the planned scope. |
| documentation.protocol | Review protocol and complete screening trail. |
| documentation.review | Independent reviewer record and resolution of disagreements. |

Example search entry using a fictional collection

```json
{"date":"2026-01-10","source":"Collection A","route":"local","query":"Inspect records A and B through 2025","outcome":"done","screened":2}
```

Use a route from the [search table](literature-search.md) or `local`. Set outcome to `done`, `partial`, or `failed`. Use `null` for an unknown screening count. A failed search does not count as a completed zero-result search.

Example candidate entry

```json
{"source":"A, Review Timing, 2022","access":"full","evidence":"Page 7, update rule","comparison":"The interval is multiplied by 0.5 after each wrong answer.","match":"direct"}
```

Access can be `full`, `abstract`, `snippet`, `metadata`, or `unavailable`. Use `direct` when full text or an explicit abstract settles every condition, `possible` for unresolved details, `partial` for a known mismatch, or `excluded` for an out-of-scope study.

The checker reports the maximum grade implied by the record and the expected verdict. Exit code 0 means the record is consistent, 1 means the decision conflicts with the record, and 2 means the input is invalid. It cannot verify source authenticity, search execution, or scientific equivalence.
