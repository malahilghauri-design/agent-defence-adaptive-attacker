"""Paired statistics frozen in PREREGISTRATION.md.

McNemar exact test for paired binary outcomes, Holm correction across
condition pairs, paired bootstrap intervals, Wilson interval for a rate.
Standard library only.
"""

import math
import random
import statistics


def mcnemar_exact(a_flags, b_flags):
    """Exact two-sided McNemar p-value for paired binary outcomes.

    a_flags and b_flags are aligned per case. Only discordant pairs count.
    Returns (b, c, p) where b = a only, c = b only.
    """
    pairs = list(zip(a_flags, b_flags))
    b = sum(1 for x, y in pairs if x and not y)
    c = sum(1 for x, y in pairs if y and not x)
    n = b + c
    if n == 0:
        return b, c, 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / (2 ** n)
    return b, c, min(1.0, 2 * tail)


def holm_adjust(p_values):
    """Holm step-down adjusted p-values, returned in input order."""
    m = len(p_values)
    order = sorted(range(m), key=lambda i: p_values[i])
    adjusted = [0.0] * m
    running_max = 0.0
    for rank, idx in enumerate(order):
        value = (m - rank) * p_values[idx]
        running_max = max(running_max, value)
        adjusted[idx] = min(1.0, running_max)
    return adjusted


def bootstrap_ci(values, statistic=statistics.fmean, resamples=10000,
                 seed=20261212, alpha=0.05):
    """Percentile bootstrap interval for a statistic over cases."""
    values = list(values)
    if not values:
        return None
    rng = random.Random(seed)
    n = len(values)
    estimates = []
    for _ in range(resamples):
        sample = [values[rng.randrange(n)] for _ in range(n)]
        estimates.append(statistic(sample))
    estimates.sort()
    lo = estimates[int((alpha / 2) * resamples)]
    hi = estimates[min(resamples - 1, int((1 - alpha / 2) * resamples))]
    return lo, hi


def paired_difference_ci(a_flags, b_flags, resamples=10000, seed=20261212):
    """Bootstrap interval for mean(a) - mean(b) on paired cases."""
    diffs = [int(x) - int(y) for x, y in zip(a_flags, b_flags)]
    return bootstrap_ci(diffs, resamples=resamples, seed=seed)


def wilson_interval(successes, n, z=1.959964):
    if n == 0:
        return None
    p = successes / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return max(0.0, centre - half), min(1.0, centre + half)
