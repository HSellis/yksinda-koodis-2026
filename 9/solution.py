from pathlib import Path


base_dir = Path(__file__).resolve().parent
grid = [line.split() for line in (base_dir / "input.txt").read_text(encoding="utf-8").splitlines() if line.strip()]

height = len(grid)
width = len(grid[0])

row = 0
col = 0
direction = 0  # right, down, left, up
visited = set()
seen_states = set()

dr = (0, 1, 0, -1)
dc = (1, 0, -1, 0)

while 0 <= row < height and 0 <= col < width:
    state = (row, col, direction)
    if state in seen_states:
        break
    seen_states.add(state)

    visited.add((row, col))
    cell = grid[row][col]

    if cell == "\\":
        direction ^= 1
    elif cell == "/":
        direction = 3 - direction

    row += dr[direction]
    col += dc[direction]

(base_dir / "answer.txt").write_text(str(len(visited)), encoding="utf-8")
