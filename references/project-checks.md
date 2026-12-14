# Project checks

Some projects need checks that ResearchLoop does not perform. Users often do not know which checks are already built in. ResearchLoop decides which of the user's requirements are missing. It does not store them itself. The [AddInstructions](https://github.com/Wang-YuLo/op_AddInstructions) skill pins them as hard rules in the project's AI rules file, such as `CLAUDE.md` or `AGENTS.md`. The host then loads them in every session.

## Built-in coverage

Compare each requirement with these built-in checks. When the match is uncertain, open the cited guide before deciding.

| Area | Built-in checks | Source |
|---|---|---|
| Search | Cutoff date, populations, languages, databases, seven search routes, search log, deduplication, earliest version, stopping reason | [Search](literature-search.md) |
| Novelty | Separate method, application, combination and validation claims; counterexample search; coverage grade and verdict; defensible wording | [Novelty](novelty-audit.md) |
| Evidence | Evidence graph, contradictions, unknowns, ranked gaps | [Graph](knowledge-map.md), [Gaps](gap-analysis.md) |
| Preregistration | Hypothesis, quantitative prediction, confidence, baseline, metric and direction, failure threshold, alternative explanation, protocol, data split, controls, seeds, environment, repetitions, resource cap, stopping rule, single changed variable | [Experiment](experiment.md) |
| Execution | Actual command, versions, data IDs, seeds, raw outputs, cost, effect against baseline, variability, deviations, synthetic data labelled | [Experiment](experiment.md) |
| Verification | Recompute effect and uncertainty; train/test overlap, leakage, tuning, seed selection, missing cases, selective reporting; simpler rival or negative control; fresh seeds, held-out data, alternate implementation, ablation, sensitivity test, independent evaluator | [Verification](verification.md) |
| Blind spots | Assumptions, contradictions, novelty, diversity, failures, evaluation, memory, process | [Blind spots](blindspots.md) |
| Scoring | Six evidence-based components; no total with unknown components | [Scoring](scoring.md) |
| Reporting | Decision first, counterexample, coverage, trial table, negative results, limitations, next check | [Reporting](reporting.md) |

Domain rules are usually missing. Examples include a required statistical test, a regulatory or ethics step, a named dataset or benchmark, per-subgroup results, hardware limits, a house style for reports, or a minimum sample size.

## customize

Input: the project's requirements, in any language and in any order.

1. **Split.** Turn the request into separate requirements, one condition each. The research question itself is not a requirement. List uncertain sentences as questions rather than rules.
2. **Classify** each requirement against the built-in coverage:
   - **Covered**: the skill already does it at the same strength. Name the built-in check. Do not pin it.
   - **Stricter**: the skill does a weaker or more general version, such as 3 seeds where the user requires 5. Pin it.
   - **New**: nothing built in matches. Pin it.
3. **Hand off.** Pass only the Stricter and New requirements to AddInstructions as permanent rules, in the user's wording, together with any `--dry-run`. In Claude Code invoke the `AddInstructions` skill. In Codex use `$AddInstructions`. AddInstructions chooses the rules file and handles duplicates and conflicts. Invoking `customize` authorizes this handoff and nothing else.
4. **Report** *Already in ResearchLoop* (requirement and built-in source) and *Handed to AddInstructions* (each requirement and why it was missing), followed by the AddInstructions report.

If AddInstructions is not installed, write nothing. Give the classification, list the requirements to pin, and link the [installation instructions](https://github.com/Wang-YuLo/op_AddInstructions).

To show, change or remove pinned rules, use AddInstructions directly.

## Requirements stated in other commands

When the request for another command, or the study charter, lists requirements, classify them as in step 2 before you start. Apply every Stricter and New requirement during this run. List them under *Not built into ResearchLoop* and ask once whether to pin them with AddInstructions. Do not hand them off unless the user agrees or asked to add them to the project.

## Applying pinned rules

The host already loads the project's rules file. For each pinned rule that bears on the current command, give a status in the deliverable: `passed` (with the evidence), `failed` or `not checked` (with the reason). A failed or unchecked rule blocks a claim that the project's requirements are met. It does not change the reliability decision defined in [verification](verification.md). A pinned rule can add a requirement. It cannot relax a ResearchLoop rule. Report any conflict and ask the user.
