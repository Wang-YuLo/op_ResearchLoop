# Research cycle

## Initialize or resume

- `init` defines the decision, scope, evidence access, baseline, success criterion, human checkpoints, open assumptions and budget. If requested, create a journal and record the charter through [memory](memory.md). Stop before starting a trial.
- `resume` restores the study and restrictions. Review unverified results first. Inspect artifacts for pending work before repeating execution. Recoveries count against the cap. Never overwrite an earlier prediction or repeat uncertain side effects.
- `loop` starts a bounded run. Use the current charter or define it before spending resources. Read the current stage only as needed. Hand off a compact record of constraints, evidence IDs, decision, uncertainties and remaining budget.

## Select the next stage

| When needed | Action |
|---|---|
| Starting with a question | [Search](literature-search.md), [map evidence](knowledge-map.md) and [identify gaps](gap-analysis.md). For a specified local test, use the supplied question and skip irrelevant retrieval. |
| Claiming novelty | [Audit](novelty-audit.md) and challenge the claim. Reopen it after method changes. |
| Choosing among alternatives | [Invent](innovation.md), [review proposals](multi-agent.md) and [check risks](blindspots.md). |
| Testing | [Register and run](experiment.md), then [verify](verification.md) against frozen conditions. |
| Interpreting | [Score](scoring.md) measured dimensions and [learn](memory.md) from the outcome. |
| Reviewing strategy | [Reflect](reflection.md) when due. For a requested synthesis consult [reporting](reporting.md). |

## Budget and stopping rules

1. Use a finite budget. Default to one round and one small local trial per round. A round targets one reviewed trial. Count any attempted round against the requested cap, including a blocked attempt. Never silently extend the budget. Identify human decision points for changing objectives, evaluation rules, or consequential actions.
2. `init` or restore the goal. Search and map sources, identify the most consequential unknown, audit novelty, and challenge assumptions. When an existing method defeats novelty, retain the negative finding. Explore replication or a separately stated contribution if useful. Lack of access cannot prove a gap.
3. Invent alternatives, run a role review and inspect blind spots. Choose a discriminating experiment within the budget. Register, execute and verify it. Separate literature coverage from experimental validity. A local result cannot establish worldwide priority.
4. Score supported dimensions, learn from the outcome, and revisit the literature for newly emerged terminology, equations or mechanisms. Record the next test and why it can change the decision. Run a short blind-spot check every round. Do the full reflection every ten reviewed trials, after repeated failures, or before changing strategy.
5. Stop on goal attainment, decisive refutation of a narrow objective, exhausted budget, missing required inputs, unrecoverable execution failure or a decision needing human judgment. After three uninformative rounds, change strategy once within budget or stop. Close with actual attempts, reviewed trials, unresolved evidence, stopping reason, and a reproducible next action. No background scheduling is implied.

Skip stages that have already been resolved or fall outside the requested scope. For a blocked stage, log the reason and what could unblock it. Keep the distinction between attempted rounds and reviewed trials.
