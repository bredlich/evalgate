"""
==================================================
Program Name: questions.py
Project: EvalGate
Author: Benjamin Redlich
Date Created: 01/12/2026
Python Version: 3.13 (CI uses 3.12)
Claude Version / Model Version: Claude Sonnet 5.5 (claude-sonnet-5-5)

Purpose:
Generates a fixed set of multiplication questions with known answers.

Each question is a dictionary with an id, a prompt and the correct answer
as a string. Both numbers are between 12 and 99. A seed makes the same
questions come out every time, so two evaluation runs can be compared on
identical questions.
==================================================
"""

import random


def make_questions(n, seed=0):
    # A local generator keeps the global random state untouched.
    rng = random.Random(seed)
    questions = []
    for i in range(n):
        a = rng.randint(12, 99)
        b = rng.randint(12, 99)
        questions.append(
            {
                "id": i,
                "prompt": f"What is {a} times {b}? Reply with the number only.",
                "answer": str(a * b),
            }
        )
    return questions