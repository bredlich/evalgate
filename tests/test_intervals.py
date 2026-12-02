"""
==================================================
Program Name: test_intervals.py
Project: EvalGate
Author: Benjamin Redlich
Date Created: 02/12/2026
Python Version: 3.13 (CI uses 3.12)
Claude Version / Model Version: Claude Sonnet 5.5 (claude-sonnet-5-5)

Purpose:
Tests for the Wilson interval in intervals.py.

The expected values were worked out separately from the code, so the tests
do not just repeat it. Also checks the edge cases of no successes and all
successes, that bad inputs raise an error, and that more data gives a
narrower interval.
==================================================
"""

from pytest import approx, raises

from evalgate.intervals import wilson_interval


def test_eight_of_ten():
    low, high = wilson_interval(8, 10)
    assert low == approx(0.490162, abs=1e-6)
    assert high == approx(0.943318, abs=1e-6)


def test_fifty_of_one_hundred():
    low, high = wilson_interval(50, 100)
    assert low == approx(0.403832, abs=1e-6)
    assert high == approx(0.596168, abs=1e-6)


def test_no_successes():
    low, high = wilson_interval(0, 10)
    assert low == approx(0.0, abs=1e-9)
    assert high == approx(0.277533, abs=1e-6)


def test_all_successes():
    low, high = wilson_interval(10, 10)
    assert low == approx(0.722467, abs=1e-6)
    assert high == approx(1.0, abs=1e-9)


def test_successes_above_n_raises():
    with raises(ValueError):
        wilson_interval(11, 10)


def test_n_of_zero_raises():
    with raises(ValueError):
        wilson_interval(0, 0)


def test_more_data_narrower_interval():
    low_small, high_small = wilson_interval(50, 100)
    low_large, high_large = wilson_interval(500, 1000)
    assert (high_large - low_large) < (high_small - low_small)