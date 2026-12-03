"""
==================================================
Program Name: mcnemar.py
Project: EvalGate
Author: Benjamin Redlich
Date Created: 03/12/2026
Python Version: 3.13 (CI uses 3.12)
Claude Version / Model Version: Claude Sonnet 5.5 (claude-sonnet-5-5)

Purpose:
Exact McNemar test for comparing two runs on the same questions.

Takes two lists of True and False, one per run, in the same question order.
Only the questions where the runs disagree carry information. If the runs
do not truly differ, each disagreement is equally likely to go either way,
so the exact test is a binomial test with probability 0.5. This is safe for
small counts, where the usual chi-squared version is only an approximation.
The test is two-sided. The method is from McNemar (1947).
==================================================
"""

from scipy.stats import binomtest


def mcnemar_exact(correct_a, correct_b):
    if len(correct_a) != len(correct_b):
        raise ValueError("runs must have the same length")
    pairs = list(zip(correct_a, correct_b))
    a_only = sum(1 for a, b in pairs if a and not b)
    b_only = sum(1 for a, b in pairs if b and not a)
    n = a_only + b_only
    # With no disagreements there is no evidence of a difference.
    if n == 0:
        return {"a_only": 0, "b_only": 0, "p_value": 1.0}
    p_value = binomtest(a_only, n, 0.5).pvalue
    return {"a_only": a_only, "b_only": b_only, "p_value": p_value}