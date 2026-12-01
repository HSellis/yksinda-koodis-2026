from decimal import Decimal
from pathlib import Path


challenge_dir = Path(__file__).resolve().parent
values = (challenge_dir / "input.txt").read_text(encoding="utf-8").split()

limit = int(values[0])
answer = sum(Decimal(temperature) < limit for temperature in values[1:])

(challenge_dir / "answer.txt").write_text(str(answer), encoding="utf-8")
