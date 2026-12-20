import os

import numpy as np


base_dir = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(base_dir, "input.txt"), "r", encoding="utf-8") as source:
    lines = [line.strip() for line in source if line.strip()]

n = int(lines[0].split(":", 1)[1].strip())
p = int(lines[1].split(":", 1)[1].strip().rstrip("%")) / 100.0

winners = [[] for _ in range(n)]
for line in lines[2:]:
    winner, loser = map(int, line.split())
    winners[loser - 1].append(winner - 1)

distribution = np.full(n, 1.0 / n, dtype=np.float64)
uniform = np.full(n, 1.0 / n, dtype=np.float64)

for _ in range(100000):
    next_distribution = np.zeros(n, dtype=np.float64)

    for i in range(n):
        if winners[i]:
            next_distribution += (1.0 - p) * distribution[i] * uniform
            share = p * distribution[i] / len(winners[i])
            for winner in winners[i]:
                next_distribution[winner] += share
        else:
            next_distribution += distribution[i] * uniform

    next_distribution /= next_distribution.sum()
    if np.abs(next_distribution - distribution).sum() < 1e-13:
        distribution = next_distribution
        break
    distribution = next_distribution

answer = int(np.argmax(distribution)) + 1

with open(os.path.join(base_dir, "answer.txt"), "w", encoding="utf-8") as target:
    target.write(str(answer))
