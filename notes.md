# Notes on first LLM calls

Notes from the first week of EvalGate. They cover how a call to a large language model (LLM) works, why two runs of the same model can differ, and what the first real evaluation run showed.

## What a prompt is

A prompt is the text sent to the model. In these tests it was one user message, for example "Name a colour."

## What a completion is

A completion is the text the model sends back. The SDK returns it as a list of blocks. The answer is in the text block, which is not always the first one, because a thinking block can come before it.

## What temperature does

Temperature is a setting that controls how random the model's word choice is. A low value makes the answers more predictable, while a high value increases the variation.

I could not test it. Haiku 5.5 rejects a temperature field with a 400 error: `temperature: Extra inputs are not permitted`. The SDK also refuses it as an argument. I do not know why, though it may be specific to this model.

## Why two runs can differ

The model samples each next word from a set of likely options, so the same prompt can produce different text. I ran two prompts five times each.

| Prompt | Result |
|---|---|
| "Name a colour." | "Blue." every time |
| "Write a one-sentence story about a fox." | Five different sentences, four of them beginning "A lonely fox followed the scent of" |

One prompt with a strong favourite answer does not show that the model is deterministic.

This matters for evaluating LLMs in EvalGate. A single run of an evaluation is one sample. Two runs of the same model on the same questions can score differently, so a difference in scores needs a stated error rate before it means anything.

## What the API call contains

```python
msg = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=1000,
    messages=[{"role": "user", "content": "Name a colour."}],
)
```

- **model:** the model to use, here `claude-haiku-5-5`
- **max_tokens:** the longest reply allowed. In the first tests some stories stopped mid sentence at 60. I raised it to 1000 for the 50 question run so that thinking would not cut off the answer.
- **messages:** a list of role and content pairs, where the role says who is speaking

I log in with `ant auth login`, so no key is stored in the repo.

## First run on 50 questions

The questions are two-digit multiplications made by `make_questions(50, seed=0)`.

| Marking rule | Score |
|---|---|
| Strict: the whole reply must be the number | 49 of 50 |
| The last number in the reply | 50 of 50 |

The one miss under strict marking was "43 × 53 = 2279". The answer is correct, but it was not in the format I asked for. The marking was at fault, not the model, so I changed the grader to take the last number in the reply.

## Points for EvalGate

1. A pass rate depends on how answers are marked. The marking rule must be fixed before two runs are compared.
2. A score of 50 of 50 leaves nothing to compare. These questions are too easy for this model, so I need a harder set before I test changes.