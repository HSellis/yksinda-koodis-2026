from functools import lru_cache


def solve(piles):
    pile_count = len(piles)
    limits = tuple(len(pile) for pile in piles)
    prefix_sums = []
    for pile in piles:
        sums = [0]
        for value in pile:
            sums.append(sums[-1] + value)
        prefix_sums.append(sums)

    @lru_cache(maxsize=None)
    def difference(removed):
        if all(removed[i] == limits[i] for i in range(pile_count)):
            return 0

        best = None
        for i in range(pile_count):
            for take in (1, 2, 3):
                old_count = removed[i]
                new_count = old_count + take
                if new_count > limits[i]:
                    continue

                taken_value = prefix_sums[i][new_count] - prefix_sums[i][old_count]
                next_removed = list(removed)
                next_removed[i] = new_count
                result = taken_value - difference(tuple(next_removed))
                if best is None or result > best:
                    best = result
        return best

    total = sum(sum(pile) for pile in piles)
    point_difference = difference(tuple(0 for _ in piles))
    return (total + point_difference) // 2


with open("input.txt", "r", encoding="utf-8") as input_file:
    piles = [
        [int(value) for value in line.split()]
        for line in input_file
        if line.strip()
    ]

answer = solve(piles)

with open("answer.txt", "w", encoding="utf-8") as output_file:
    output_file.write(str(answer))
