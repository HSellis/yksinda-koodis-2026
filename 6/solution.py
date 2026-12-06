from pathlib import Path


challenge_dir = Path(__file__).parent
lines = (challenge_dir / "input.txt").read_text(encoding="utf-8").splitlines()
separator = lines.index("")

stock = {}
for line in lines[:separator]:
    name, quantity = line.split(": ")
    stock[name] = int(quantity)

unfulfilled = 0
for name in lines[separator + 1 :]:
    if stock.get(name, 0) > 0:
        stock[name] -= 1
    else:
        unfulfilled += 1

(challenge_dir / "answer.txt").write_text(str(unfulfilled), encoding="utf-8")
