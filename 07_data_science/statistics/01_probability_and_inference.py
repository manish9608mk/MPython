"""Compact standard-library statistics reference.

Population variance divides by N; sample variance divides by n-1.
Standard deviation describes spread; standard error describes estimator
variability under a sampling model. Correlation is not causation.
A confidence interval has repeated-sampling coverage under assumptions;
it does not give a probability that a fixed parameter is in this interval.
This lab uses a seeded bootstrap and an exact randomization test.
See the existing A/B notebook for SRM, CUPED, power and business decisions.
"""
from itertools import combinations
from math import isclose, sqrt
from random import Random
from statistics import mean, pvariance, variance, stdev, correlation

def bootstrap_mean(sample, draws=2000, seed=42):
    if not sample or draws < 100:
        raise ValueError("Need nonempty sample and at least 100 draws")
    rng = Random(seed)
    estimates = sorted(mean(rng.choices(sample,k=len(sample))) for _ in range(draws))
    # Simple empirical percentile interval; not universally appropriate.
    return estimates[int(.025*(draws-1))], estimates[int(.975*(draws-1))]

def exact_permutation(a,b):
    # Exchangeability under the null is required. Tiny samples only:
    # the number of assignments grows combinatorially.
    if not a or not b or len(a)+len(b)>16:
        raise ValueError("Use nonempty groups with at most 16 total observations")
    pooled = tuple(a)+tuple(b)
    n = len(a)
    observed = abs(mean(a)-mean(b))
    extreme = total = 0
    for left in combinations(range(len(pooled)),n):
        chosen = set(left)
        difference = abs(mean(pooled[i] for i in chosen) -
                         mean(pooled[i] for i in range(len(pooled)) if i not in chosen))
        total += 1
        extreme += difference >= observed - 1e-12
    return extreme/total

def main():
    sample = [2,4,6,8,10]
    assert mean(sample) == 6
    assert pvariance(sample) == 8 and variance(sample) == 10
    assert isclose(stdev(sample)/sqrt(len(sample)),sqrt(2))
    assert isclose(correlation(sample,[1,2,3,4,5]),1)
    # Bayes: P(A|B) = P(B|A)P(A)/P(B).
    prior, sensitivity, false_positive = .1,.8,.2
    posterior = sensitivity*prior/(sensitivity*prior+false_positive*(1-prior))
    assert isclose(posterior,4/13)
    lo,hi = bootstrap_mean(sample)
    assert lo < mean(sample) < hi
    assert isclose(exact_permutation([1,2,3],[8,9,10]),.1)
    print("Probability, descriptive statistics and inference checks passed")

if __name__ == "__main__":
    main()
