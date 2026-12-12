# Verify a result

Recover the original plan, observed output and protocol deviations. A missing plan prevents a claim of preregistered success. Clearly label retrospective checks.

1. Recompute the effect, units, denominator, ties and uncertainty from raw observations. Check that the stated direction and failure threshold match the frozen prediction.
2. Check overlap between training and evaluation data, test leakage, parameter tuning, selection of seeds, missing cases and selective reporting. Compare with a simpler rival or negative control.
3. When feasible, reproduce with fresh seeds, a held-out dataset, an alternate implementation, ablation, sensitivity test or independent evaluator. Distinguish an arithmetic check from an actual reproduction. Include the commands, versions and scope of what was verified.
4. Decide reliability separately from support for the hypothesis. A failed prediction can be a confirmed measurement. Use `confirmed` for trustworthy supported or failed observations, `rejected` for invalid measurements, and `inconclusive` for insufficient evidence. Never confirm an execution error or inconclusive outcome.

Return the trial ID, original prediction, observed effect, checks performed, validity decision, strongest remaining threat and next step. Append a verification only after a result. For corrections retain the old decision and link a new trial or note. Do not change the protected test or metric to rescue a result.
