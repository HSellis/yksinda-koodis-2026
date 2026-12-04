from pathlib import Path


directory = Path(__file__).resolve().parent
digits = (directory / "input.txt").read_text().strip()

sixes = 0
pairs = 0
for digit in digits:
    if digit == "6":
        sixes += 1
    elif digit == "7":
        pairs += sixes

(directory / "answer.txt").write_text(str(pairs))
