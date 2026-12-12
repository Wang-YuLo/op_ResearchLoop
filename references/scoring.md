# Research value and allocation

Normalize each score to [0,1] with declared anchors and common baselines. Weight performance 30%, novelty 20%, information gain 20%, reproducibility 15%, diversity 10%, simplicity 5%. Show the weighted total only when all inputs have evidence. Leave unknown components unscored. Do not use a score to override contrary evidence, a failed control or an unresolved novelty claim. Compare calibration only over reviewed, confirmed binary outcomes.

| Component | 0 anchor | 1 anchor |
|---|---|---|
| Performance | No gain on the frozen metric | Target gain achieved |
| Novelty | Known equivalent | Distinct contribution supported within a documented search scope |
| Information | No uncertainty resolved | A decisive test resolves a key uncertainty |
| Reproducibility | A documented failure to reproduce | Independent repeat under a specified protocol |
| Diversity | Same mechanism and failure mode | Distinct mechanism covering an unexplored behavior |
| Simplicity | Excess complexity or cost | Minimal mechanism meeting the stated design constraints |

Adjust anchors to the field before comparison. State the evidence for intermediate values. Unavailable evidence is unknown. A coverage grade is not a numerical novelty score. A credible negative result can be highly informative. Report ranks over identical measured components only, and include a sensitivity check when weights could reverse the decision.

For a journal, complete a review before appending a score. The helper uses the six default weights. If weights differ or any input is missing, keep a labeled note with the available evidence instead. Never mislabel a custom total as the default score.

For allocation see [innovation](innovation.md). The helper's `allocate` command converts a positive integer budget to whole units by largest remainder. Keep one promising representative from distinct families when possible.
