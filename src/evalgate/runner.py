"""
==================================================
Program Name: runner.py
Project: EvalGate
Author: Benjamin Redlich
Date Created: 02/12/2026
Python Version: 3.13 (CI uses 3.12)
Claude Version / Model Version: Claude Sonnet 5.5 (claude-sonnet-5-5)

Purpose:
Runs a model over a list of questions and marks each reply correct or not.

The model is any function that takes a prompt and returns text. Tests pass
in fake models, so the API is never called in tests or CI. Results are
saved to and loaded from a JSON file.
==================================================
"""

import json


def run_eval(model_fn, questions):
    results = []
    for q in questions:
        reply = model_fn(q["prompt"])
        # Models often add a full stop or a comma to a number, so strip both.
        cleaned = reply.strip().rstrip(".").replace(",", "")
        results.append(
            {
                "id": q["id"],
                "reply": reply,
                "correct": cleaned == q["answer"],
            }
        )
    return results


def save_results(results, path):
    with open(path, "w") as f:
        json.dump(results, f, indent=2)


def load_results(path):
    with open(path) as f:
        return json.load(f)