import random


def make_questions(n, seed=0):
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