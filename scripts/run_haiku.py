"""
==================================================
Program Name: run_haiku.py
Project: EvalGate
Author: Benjamin Redlich
Date Created: 02/12/2026
Python Version: 3.13 (CI uses 3.12)
Claude Version / Model Version: Claude Sonnet 5.5 (claude-sonnet-5-5)

Purpose:
Runs claude-haiku-5-5 on 50 multiplication questions and saves the results.

This script calls the API, so it is run by hand and never in tests or CI.
Login is by ant auth login, so no key is stored in the repo. It prints the
score and every reply that was marked wrong, so I can check whether the
model or the marking is incorrect.
==================================================
"""

import anthropic

from evalgate.questions import make_questions
from evalgate.runner import run_eval, save_results

client = anthropic.Anthropic()


def haiku(prompt):
    msg = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}],
    )
    # The reply can start with a thinking block, so keep only the text blocks.
    return "".join(b.text for b in msg.content if b.type == "text")

questions = make_questions(50, seed=0)
results = run_eval(haiku, questions)
save_results(results, "results/haiku_run1.json")

correct = sum(r["correct"] for r in results)
print(f"{correct} of {len(results)} correct")
for r in results:
    if not r["correct"]:
        print(r["id"], repr(r["reply"]))