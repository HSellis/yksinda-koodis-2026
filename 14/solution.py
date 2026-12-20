from pathlib import Path


base = Path(__file__).resolve().parent

nodes = {}
for line in (base / "input.txt").read_text().splitlines():
    if not line.strip():
        continue
    name, rest = line.split(":", 1)
    left, right, direction = rest.strip().split()
    nodes[name] = (left, right, direction)

k = 10**15
current = "START"

while current not in nodes:
    raise RuntimeError("Reached a leaf before finding START traversal")

while current in nodes:
    left, right, direction = nodes[current]
    if k % 2 == 1:
        goes_left = direction == "<"
        k = (k + 1) // 2
    else:
        goes_left = direction == ">"
        k //= 2
    current = left if goes_left else right

(base / "answer.txt").write_text(current)
