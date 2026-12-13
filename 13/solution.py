import bisect
from pathlib import Path


def solve() -> int:
    directory = Path(__file__).resolve().parent
    with (directory / "input.txt").open("r", encoding="utf-8") as source:
        first_line = source.readline()
        allowed = sorted(map(int, first_line.split()))

        intervals = []
        for line in source:
            line = line.strip()
            if line:
                left, right = map(int, line.split("-", 1))
                intervals.append((left, right))

    intervals.sort(key=lambda interval: interval[1])

    sensor_count = 0
    last_sensor = None

    for left, right in intervals:
        if last_sensor is not None and left <= last_sensor < right:
            continue

        index = bisect.bisect_left(allowed, right) - 1
        while index >= 0 and allowed[index] < left:
            index -= 1

        if index >= 0:
            last_sensor = allowed[index]
            sensor_count += 1

    return sensor_count


if __name__ == "__main__":
    answer = solve()
    directory = Path(__file__).resolve().parent
    with (directory / "answer.txt").open("w", encoding="utf-8") as destination:
        destination.write(str(answer))
