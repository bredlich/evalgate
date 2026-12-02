"""
==================================================
Program Name: test_runner.py
Project: EvalGate
Author: Benjamin Redlich
Date Created: 02/12/2026
Python Version: 3.13 (CI uses 3.12)
Claude Version / Model Version: Claude Sonnet 5.5 (claude-sonnet-5-5)

Purpose:
Tests for the runner in runner.py, using fake models.

One fake model is always right and one is always wrong, so the correct
score is known in advance. Also checks that a reply with a comma and a full
stop is accepted, that working before the answer is accepted, that a reply
with no number is marked wrong, and that results survive being saved and
loaded.
==================================================
"""

from evalgate.questions import make_questions
from evalgate.runner import load_results, run_eval, save_results


def perfect_model(prompt):
    words = prompt.split()
    a = int(words[2])
    b = int(words[4].rstrip("?"))
    return str(a * b)


def wrong_model(prompt):
    return "0"


def test_perfect_model_all_correct():
    results = run_eval(perfect_model, make_questions(10))
    assert all(r["correct"] for r in results)


def test_wrong_model_all_wrong():
    results = run_eval(wrong_model, make_questions(10))
    assert not any(r["correct"] for r in results)


def test_full_stop_and_comma_accepted():
    questions = [{"id": 0, "prompt": "x", "answer": "1234"}]
    results = run_eval(lambda p: "1,234.", questions)
    assert results[0]["correct"]


def test_working_before_answer_accepted():
    questions = [{"id": 0, "prompt": "x", "answer": "2279"}]
    results = run_eval(lambda p: "43 × 53 = 2279", questions)
    assert results[0]["correct"]


def test_reply_with_no_number_is_wrong():
    questions = [{"id": 0, "prompt": "x", "answer": "2279"}]
    results = run_eval(lambda p: "I am not sure", questions)
    assert not results[0]["correct"]


def test_save_and_load(tmp_path):
    results = run_eval(perfect_model, make_questions(5))
    path = tmp_path / "results.json"
    save_results(results, path)
    assert load_results(path) == results