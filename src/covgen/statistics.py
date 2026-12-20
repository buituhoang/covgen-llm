"""Seeded percentile bootstrap and exact signed-rank sign permutations.

No asymptotic approximation: ties receive average ranks, zeros are discarded
(Wilcox convention). The signed-rank null assumes symmetric independent paired
differences. Independent Random/LLM samples are never paired by seed number.
"""

import math
import random
import statistics


def _percentile(values, probability):
    position = (len(values) - 1) * probability
    low = math.floor(position)
    high = math.ceil(position)
    return values[low] + (values[high] - values[low]) * (position - low)


def paired_statistics(differences, *, resamples=10000, seed=2026):
    values = [round(float(value), 12) for value in differences]
    if any(not math.isfinite(value) for value in values):
        raise ValueError("differences must be finite")
    result = {"n": len(values), "mean_delta": statistics.mean(values) if values else None,
              "median_delta": statistics.median(values) if values else None,
              "bootstrap_mean_ci95": None, "wilcoxon": None,
              "resamples": resamples, "seed": seed}
    if len(values) < 2:
        result["status"] = "insufficient_samples"
        return result
    if type(resamples) is not int or resamples < 1:
        raise ValueError("resamples must be a positive integer")
    rng = random.Random(seed)
    means = sorted(statistics.mean(rng.choices(values, k=len(values))) for _ in range(resamples))
    result["bootstrap_mean_ci95"] = [_percentile(means, .025), _percentile(means, .975)]
    nonzero = sorted((abs(v), v > 0) for v in values if v != 0)
    # Twice the average rank is integral even with ties.
    ranks, positive_sum = [], 0
    start = 0
    while start < len(nonzero):
        end = start + 1
        while end < len(nonzero) and nonzero[end][0] == nonzero[start][0]:
            end += 1
        doubled_rank = start + 1 + end
        ranks.extend([doubled_rank] * (end - start))
        positive_sum += doubled_rank * sum(sign for _, sign in nonzero[start:end])
        start = end
    # Distribution of positive-rank sums over all 2**n equiprobable signs.
    distribution = {0: 1}
    for rank in ranks:
        updated = dict(distribution)
        for total, count in distribution.items():
            updated[total + rank] = updated.get(total + rank, 0) + count
        distribution = updated
    total_rank = sum(ranks)
    observed = min(positive_sum, total_rank - positive_sum)
    extreme = sum(count for total, count in distribution.items()
                  if total <= observed or total >= total_rank - observed)
    result["wilcoxon"] = {"statistic": observed / 2, "p_value": extreme / (2 ** len(ranks)),
                           "nonzero_n": len(ranks), "zero_method": "wilcox",
                           "method": "exact sign permutations with average ranks for ties",
                           "alternative": "two-sided"}
    result["status"] = "small_sample" if len(values) < 10 else "computed"
    return result


def independent_statistics(left, right, *, resamples=10000, seed=2026):
    """Independent bootstrap/permutation of mean(left)-mean(right), no seed pairing."""
    if type(resamples) is not int or resamples < 1:
        raise ValueError("resamples must be a positive integer")
    if any(not math.isfinite(value) for value in list(left) + list(right)):
        raise ValueError("samples must be finite")
    result = {"n_left": len(left), "n_right": len(right), "mean_delta": None,
              "bootstrap_mean_ci95": None, "p_value": None,
              "method": "independent percentile bootstrap; Monte Carlo label permutation",
              "resamples": resamples, "seed": seed}
    if left and right:
        result["mean_delta"] = statistics.mean(left) - statistics.mean(right)
    if len(left) < 2 or len(right) < 2:
        result["status"] = "insufficient_samples"
        return result
    rng = random.Random(seed)
    differences = sorted(statistics.mean(rng.choices(left, k=len(left))) -
                         statistics.mean(rng.choices(right, k=len(right))) for _ in range(resamples))
    result["bootstrap_mean_ci95"] = [_percentile(differences, .025), _percentile(differences, .975)]
    pooled = list(left) + list(right)
    extreme = 0
    for _ in range(resamples):
        rng.shuffle(pooled)
        delta = statistics.mean(pooled[:len(left)]) - statistics.mean(pooled[len(left):])
        extreme += abs(delta) >= abs(result["mean_delta"]) - 1e-12
    result["p_value"] = (extreme + 1) / (resamples + 1)
    result["status"] = "small_sample" if min(len(left), len(right)) < 10 else "computed"
    return result


def compare_runs(grouped, pairs):
    metrics = ("statement_coverage", "branch_coverage", "mutation_score_conservative")
    comparisons = {}
    for label, paired_rows in pairs.items():
        comparisons[label] = {metric: paired_statistics(
            [row[metric + "_delta"] for row in paired_rows if row.get(metric + "_delta") is not None])
            for metric in metrics}
    comparisons["direct_minus_random"] = {metric: independent_statistics(
        [r[metric] for r in grouped.get("direct", []) if r.get(metric) is not None],
        [r[metric] for r in grouped.get("random", []) if r.get(metric) is not None])
        for metric in metrics}
    # Holm across all available p-values in this output, preserving raw values.
    available = []
    for methods in comparisons.values():
        for result in methods.values():
            test = result.get("wilcoxon") or result
            if test.get("p_value") is not None:
                available.append(test)
    maximum = 0
    for index, test in enumerate(sorted(available, key=lambda r: r["p_value"])):
        maximum = max(maximum, min(1, test["p_value"] * (len(available) - index)))
        test["p_value_holm"] = maximum
    return {"comparisons": comparisons, "confidence_level": .95,
            "warning": "Exploratory for pilot; small or degenerate samples do not establish general efficacy. "
                       "Paired bootstrap resamples seed blocks; independent samples resample each method. "
                       "Percentile intervals are not adjusted for multiple comparisons. "
                       "Signed-rank inference assumes symmetric independent paired differences."}
