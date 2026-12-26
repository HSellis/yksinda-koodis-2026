import re
from pathlib import Path


def run_cost(length):
    if length == 1:
        return 1
    return 1 + len(str(length))


directory = Path(__file__).resolve().parent

with (directory / "input.txt").open("r", encoding="utf-8") as source:
    lines = source.read().splitlines()

image = re.match(r"^pilt:\s*(.*)$", lines[0]).group(1)
k = int(lines[1].split(":", 1)[1].strip())

empty = (None, 0)
dp = [{empty: 0}]
for _ in range(k):
    dp.append({})

for pixel in image:
    next_dp = [{} for _ in range(k + 1)]

    for deletions, states in enumerate(dp):
        if deletions < k:
            target = next_dp[deletions + 1]
            for state, cost in states.items():
                if cost < target.get(state, float("inf")):
                    target[state] = cost

        target = next_dp[deletions]
        for (last, run_length), cost in states.items():
            if last == pixel:
                new_state = (pixel, run_length + 1)
                new_cost = cost - run_cost(run_length) + run_cost(run_length + 1)
            else:
                new_state = (pixel, 1)
                new_cost = cost + 1

            if new_cost < target.get(new_state, float("inf")):
                target[new_state] = new_cost

    dp = next_dp

answer = min(cost for states in dp for cost in states.values())

with (directory / "answer.txt").open("w", encoding="utf-8", newline="\n") as output:
    output.write(str(answer))
