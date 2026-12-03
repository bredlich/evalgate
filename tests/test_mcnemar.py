"""
==================================================
Program Name: test_mcnemar.py
Project: EvalGate
Author: Benjamin Redlich
Date Created: 03/12/2026
Python Version: 3.13 (CI uses 3.12)
Claude Version / Model Version: Claude Sonnet 5.5 (claude-sonnet-5-5)

Purpose:
Tests for the exact McNemar test in mcnemar.py.

The expected p-values were worked out by hand from the binomial
distribution, for example 2 x 11 / 1024 = 0.021484 for 1 against 9. Also
checks that the order of the runs does not change the p-value, that
questions both runs agree on do not change it, and that runs of different
lengths raise an error.
==================================================
"""

from pytest import approx, raises

from evalgate.mcnemar import mcnemar_exact


def make_runs(a_only, b_only, both_right=0, both_wrong=0):
    run_a = [True] * a_only + [False] * b_only
    run_b = [False] * a_only + [True] * b_only
    run_a += [True] * both_right + [False] * both_wrong
    run_b += [True] * both_right + [False] * both_wrong
    return run_a, run_b


def test_one_against_nine():
    result = mcnemar_exact(*make_runs(1, 9))
    assert result["a_only"] == 1
    assert result["b_only"] == 9
    assert result["p_value"] == approx(0.021484, abs=1e-6)


def test_equal_disagreements():
    result = mcnemar_exact(*make_runs(5, 5))
    assert result["p_value"] == approx(1.0)


def test_no_disagreements():
    result = mcnemar_exact(*make_runs(0, 0, both_right=10))
    assert result["p_value"] == approx(1.0)


def test_zero_against_five():
    result = mcnemar_exact(*make_runs(0, 5))
    assert result["p_value"] == approx(0.0625, abs=1e-6)


def test_order_of_runs_does_not_change_p():
    run_a, run_b = make_runs(3, 7)
    forward = mcnemar_exact(run_a, run_b)
    backward = mcnemar_exact(run_b, run_a)
    assert forward["p_value"] == approx(backward["p_value"])
    assert forward["a_only"] == backward["b_only"]


def test_agreeing_questions_do_not_change_p():
    small = mcnemar_exact(*make_runs(1, 9))
    large = mcnemar_exact(*make_runs(1, 9, both_right=40, both_wrong=10))
    assert small["p_value"] == approx(large["p_value"])


def test_different_lengths_raises():
    with raises(ValueError):
        mcnemar_exact([True, False], [True])