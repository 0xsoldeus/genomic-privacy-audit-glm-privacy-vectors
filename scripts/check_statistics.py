#!/usr/bin/env python3
"""Verify aggregate arithmetic only. This is NOT independent model replication.

Uses reported counts from a previously supplied synthetic SimpleDNALM pilot.
No model weights, genomic sequences or raw per-canary vectors are required.
"""
from math import comb, factorial, sqrt

N = 100
Q = 25
Z = 1.959963984540054
REPORTED = {
    ("ppl", "ext"): 3,
    ("ext", "ppl"): 6,
    ("ppl", "mia"): 0,
    ("mia", "ppl"): 0,
    ("ext", "mia"): 4,
    ("mia", "ext"): 4,
}


def wilson_interval(k, n=Q, z=Z):
    """Two-sided Wilson score interval (normal approximation)."""
    if not (0 <= k <= n and n > 0):
        raise ValueError("Invalid success count or denominator")
    p = k / n
    d = 1 + z * z / n
    center = (p + z * z / (2 * n)) / d
    half = (z / d) * sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, center - half), min(1.0, center + half)


def hypergeom_pmf(overlap, total=N, low_size=Q, high_size=Q):
    """Exact count distribution when two fixed-sized sets are randomized."""
    if not (0 <= overlap <= min(low_size, high_size)):
        return 0.0
    if high_size - overlap > total - low_size:
        return 0.0
    return (comb(low_size, overlap) * comb(total - low_size, high_size - overlap)
            / comb(total, high_size))


def binomial_upper_tail(k, n=Q, p=0.05):
    """Policy-threshold check; not the random-ranking independence test."""
    return sum(comb(n, j) * p**j * (1-p)**(n-j) for j in range(k, n+1))


def main():
    print("Reported aggregate quartile-disagreement results, not reproduced training")
    print("u -> v                  count    rate       Wilson 95% CI     tail vs p=.05")
    for pair, k in REPORTED.items():
        lo, hi = wilson_interval(k)
        print(f"{pair[0]:>3} -> {pair[1]:<3}            {k:>2}/{Q}     {k/Q:>4.2f}       [{lo:.3f}, {hi:.3f}]    {binomial_upper_tail(k):.5f}")
    print()
    print(f"Independent-rank conditional overlap expectation: {Q/N:.4f}")
    print(f"Independent-rank joint event probability: {(Q/N)**2:.4f}")
    print(f"Random-rank expected overlap count: {Q*Q/N:.2f}")
    print(f"Hypergeometric probability mass sums to: {sum(hypergeom_pmf(k) for k in range(Q+1)):.12f}")
    print(f"Five-model permutation space: 5! = {factorial(5)}")
    print(f"Two-sided extreme permutation floor (two opposite extreme ranks): {2/factorial(5):.6f}")
    # Stable, assumption-explicit checks.
    assert abs(sum(hypergeom_pmf(k) for k in range(Q+1)) - 1) < 1e-12
    assert abs(wilson_interval(0)[0]) < 1e-12  # floating-point lower bound ≈ 0
    assert abs(wilson_interval(0)[1] - .1332) < .001
    assert abs(REPORTED[("ext", "ppl")] / Q - .24) < 1e-12
    print("\nAggregate arithmetic checks PASSED (not an independent pilot replication).")


if __name__ == "__main__":
    main()
