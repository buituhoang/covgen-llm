import pytest

from covgen.statistics import independent_statistics, paired_statistics


def test_exact_signed_rank_known_no_tie_result_and_sign_symmetry():
    positive = paired_statistics([1, 2, 3, 4, 5], resamples=100)
    negative = paired_statistics([-1, -2, -3, -4, -5], resamples=100)
    assert positive['wilcoxon']['statistic'] == 0
    assert positive['wilcoxon']['p_value'] == 2 / 32
    assert negative['wilcoxon'] == positive['wilcoxon']


def test_ties_zeros_and_all_zero_have_defined_exact_probabilities():
    tied = paired_statistics([0, 1, 1, -1], resamples=100)
    assert tied['wilcoxon']['statistic'] == 2
    assert tied['wilcoxon']['p_value'] == 1
    assert tied['wilcoxon']['nonzero_n'] == 3
    zero = paired_statistics([0] * 10, resamples=100)
    assert zero['wilcoxon']['p_value'] == 1
    assert zero['bootstrap_mean_ci95'] == [0, 0]


def test_bootstrap_is_reproducible_and_single_observation_has_no_inference():
    first = paired_statistics([1, 2, 3, 4], resamples=500)
    assert first == paired_statistics([1, 2, 3, 4], resamples=500)
    low, high = first['bootstrap_mean_ci95']
    assert low <= first['mean_delta'] <= high
    assert paired_statistics([1])['wilcoxon'] is None
    assert paired_statistics([])['mean_delta'] is None
    with pytest.raises(ValueError):
        paired_statistics([float('inf'), 1])


def test_independent_comparison_supports_unequal_sample_sizes_without_seed_pairing():
    result = independent_statistics([4, 4, 4], [1, 1], resamples=500)
    assert result['mean_delta'] == 3
    assert result['bootstrap_mean_ci95'] == [3, 3]
    assert 0 < result['p_value'] <= 1
    assert result == independent_statistics([4, 4, 4], [1, 1], resamples=500)
    assert independent_statistics([4], [1, 2])['p_value'] is None
