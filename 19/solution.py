from pathlib import Path


def minimum_edits(source: str, target: str) -> int:
    n = len(source)
    m = len(target)

    # Myers' shortest-edit-script algorithm.  Unmatched text at the end
    # of source is ignored, because the received message may end at any
    # point in source.
    v = {1: 0}

    for d in range(m + 1):
        for k in range(-d, d + 1, 2):
            if k == -d or (k != d and v.get(k - 1, -1) < v.get(k + 1, -1)):
                x = v.get(k + 1, 0)
            else:
                x = v.get(k - 1, 0) + 1

            y = x - k

            while x < n and y < m and source[x] == target[y]:
                x += 1
                y += 1

            v[k] = x

            if y >= m:
                return d

    return m


base = Path(__file__).resolve().parent
lines = (base / "input.txt").read_text(encoding="ascii").splitlines()
sent = lines[0]
received = lines[1]

answer = minimum_edits(sent, received)
(base / "answer.txt").write_text(str(answer), encoding="ascii")
