# Comparison (pilot)

Actual measured runs only; missing values mean unknown/not measured.
Manual is currently an assistant-authored draft, not an independently authored human baseline.

| Method | n | Tests (mean) | SC % | BC % | FC % | Mutation conservative % |
|---|---:|---:|---:|---:|---:|---:|
| direct | 2 | 6.00 | 71.71 | 58.04 | 100.00 | 52.67 |
| guided | 2 | 18.00 | 94.08 | 91.96 | 100.00 | 79.01 |
| manual | 1 | 38.00 | 100.00 | 100.00 | 100.00 | 90.08 |
| random | 10 | 97.60 | 88.42 | 83.39 | 100.00 | 69.01 |
| unguided | 2 | 18.00 | 88.16 | 83.93 | 100.00 | 80.15 |

Mutation score includes unreviewed possible equivalents in its denominator; it is a conservative estimate pending equivalence review.

Evidence: runs.csv (counts, timing, tokens and cost), validation.csv (candidate decisions), rounds.csv (coverage trajectory and newly covered arcs), mutants.csv (states and killing tests).
Paired deltas and added/lost mutant kills are in summary.json; null means unmeasured.
Round coverage identifies arcs gained by the cumulative suite, not causal attribution to one test. Mutation is measured only on final suites, not on every feedback round.
P3/P4 reuse their initial response: per-strategy token/cost totals must not be summed as actual billing. Estimated cost is separate from unknown actual cost.

statistics.json contains paired bootstrap intervals and exact signed-rank sign permutations for matched LLM strategies; Direct/Random uses independent resampling and label permutation. Fewer than two samples leaves inference null. Raw and Holm-adjusted p-values are separate. Pilot inference remains exploratory; intervals may degenerate at a coverage ceiling.
