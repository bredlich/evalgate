"""
==================================================
Program Name: intervals.py
Project: EvalGate
Author: Benjamin Redlich
Date Created: 02/12/2026
Python Version: 3.13 (CI uses 3.12)
Claude Version / Model Version: Claude Sonnet 5.5 (claude-sonnet-5-5)

Purpose:
Wilson confidence interval for a pass rate.

Given a number of successes out of n questions, it returns a lower and an
upper bound for the true pass rate. The simple normal interval can go below
0 or above 1 when n is small or the rate is near 0 or 1. The Wilson interval
stays inside that range. The method is from Wilson (1927).
==================================================
"""

from math import sqrt

from scipy.stats import norm


def wilson_interval(successes, n, confidence=0.95):
    if n <= 0:
        raise ValueError("n must be positive")
    if not 0 <= successes <= n:
        raise ValueError("successes must be between 0 and n")
    # z is the normal quantile for the chosen confidence level.
    z = norm.ppf(1 - (1 - confidence) / 2)
    p = successes / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return max(0.0, centre - half), min(1.0, centre + half)