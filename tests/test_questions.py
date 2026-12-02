"""
==================================================
Program Name: test_questions.py
Project: EvalGate
Author: Benjamin Redlich
Date Created: 01/12/2026
Python Version: 3.13 (CI uses 3.12)
Claude Version / Model Version: Claude Sonnet 5.5 (claude-sonnet-5-5)

Purpose:
Tests for the question set in questions.py.

Checks the number of questions, that the same seed gives the same
questions, that a different seed gives different questions, and that each
stored answer matches the numbers in its prompt.
==================================================
"""

from evalgate.questions import make_questions


def test_length():
    assert len(make_questions(30)) == 30


def test_same_seed_same_questions():
    assert make_questions(10, seed=1) == make_questions(10, seed=1)


def test_different_seed_differs():
    assert make_questions(10, seed=1) != make_questions(10, seed=2)


def test_answers_match_prompts():
    for q in make_questions(20):
        words = q["prompt"].split()
        a = int(words[2])
        b = int(words[4].rstrip("?"))
        assert q["answer"] == str(a * b)