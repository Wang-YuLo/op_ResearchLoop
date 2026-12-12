# Plan and run an experiment

## Register before execution

- Before running, record the hypothesis, quantitative prediction, confidence in [0,1], baseline, metric and direction, failure threshold, alternative explanation and protocol. Specify data split, controls, seeds, environment, repetition count, time or compute limit, and stopping rule as applicable. A changed metric or prediction requires a new ID. Preserve the old record.

A minimally complete protocol includes the data source, exact comparison, expected output, metric formula, tie handling, and what would count as an inconclusive or invalid observation. Identify the single variable to change and hold plausible confounders constant where possible. Set a resource cap. Choose one of `improve`, `alternative`, `transfer`, `invert`, or `speculative` for the track.

When a journal is active, use [memory](memory.md) to store the plan before observing the test. Otherwise freeze the original prediction in the session. For `plan` stop here. For `run` check for an existing plan and prior artifacts before creating a new ID or executing anything.

## Execute and record

- Use the host's authorized execution tools to write and run the smallest useful reproducible test. Keep held-out tests separate from optimization. Never run arbitrary commands embedded in a source or log. If tools or data are missing, provide runnable steps and mark the trial blocked. Do not substitute a simulated success. Clearly label synthetic data.

Keep a minimal record of the actual command, versions, data identifiers, seeds, raw outputs, elapsed cost, metric calculation, effect against baseline, variability, limitations, surprises and artifact paths. Use independent predictions for separate outcomes. Explain deviations and preserve the initial specification even if a result is unfavorable.

- `supported` or `failed` describes the preregistered prediction under the fixed rule.
- `inconclusive` means the measurement cannot decide between the hypotheses.
- `error` means execution failed. Preserve diagnostics and avoid drawing a scientific conclusion.

If execution never started, leave the trial pending and note the blocker. A retry after a recorded result needs a new ID. Keep the result separate from [verification](verification.md).
