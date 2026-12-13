import json


def weighted_sum(items: list, depth: int = 1) -> int:
    total = 0
    for item in items:
        if isinstance(item, list):
            total += weighted_sum(item, depth + 1)
        else:
            total += item * depth
    return total


with open("10/input.txt", "r", encoding="utf-8") as input_file:
    nested = json.load(input_file)

answer = weighted_sum(nested)

with open("10/answer.txt", "w", encoding="utf-8") as output_file:
    output_file.write(str(answer))
