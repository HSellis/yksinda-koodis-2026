from pathlib import Path


folder = Path(__file__).resolve().parent

lines = (folder / "input.txt").read_text(encoding="utf-8").splitlines()
m = int(lines[0].split(":", 1)[1].strip())
sizes = list(map(int, lines[1].split(":", 1)[1].strip().split()))


def fits(length):
    if length > len(sizes):
        return False

    window_sum = sum(sizes[:length])
    if window_sum > m:
        return False

    for i in range(length, len(sizes)):
        window_sum += sizes[i] - sizes[i - length]
        if window_sum > m:
            return False

    return True


lo, hi = 1, len(sizes)
while lo < hi:
    mid = (lo + hi + 1) // 2
    if fits(mid):
        lo = mid
    else:
        hi = mid - 1

(folder / "answer.txt").write_text(str(lo), encoding="utf-8")
