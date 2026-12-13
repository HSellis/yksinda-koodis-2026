from pathlib import Path
from math import prod


base = Path(__file__).resolve().parent
lines = (base / "input.txt").read_text(encoding="utf-8").splitlines()

k = int(lines[0].split(":", 1)[1].strip())
pieces = {}
for line in lines[1:]:
    if not line.strip():
        continue
    piece_id, pattern = line.split(":", 1)
    pieces[int(piece_id.strip())] = pattern.strip()

first_id = int(lines[1].split(":", 1)[0].strip())
by_first_letter = {pattern[0]: (piece_id, pattern)
                   for piece_id, pattern in pieces.items()}

used = []
current_id = first_id
seen = set()

while True:
    if current_id in seen:
        break
    seen.add(current_id)
    pattern = pieces[current_id]
    used.append((current_id, pattern))
    end_letter = pattern[-1]
    next_piece = by_first_letter.get(end_letter)
    if next_piece is None:
        break
    current_id = next_piece[0]

is_closed = len(used) > 0 and used[0][1][0] == used[-1][1][-1]
perimeter = 4 * (k - 1)
covered = sum(len(pattern) for _, pattern in used) - len(used)

corners = {i * (k - 1) for i in range(5)}
position = 0
valid_corners = True
for _, pattern in used:
    end_position = position + len(pattern) - 1
    if any(position < corner < end_position for corner in corners):
        valid_corners = False
    position = end_position

if not is_closed or covered != perimeter or position != perimeter or not valid_corners:
    raise RuntimeError(
        f"Raami ei leitud: suletud={is_closed}, katvus={covered}, "
        f"positsioon={position}, nurkade kontroll={valid_corners}"
    )

unused_product = prod(
    piece_id for piece_id in pieces if piece_id not in seen
)
(base / "answer.txt").write_text(
    str(unused_product),
    encoding="ascii",
)
