from pathlib import Path


def main():
    moves = (Path(__file__).parent / "input.txt").read_text().strip()
    x = y = 0
    cleaned = {(x, y)}

    for move in moves:
        if move == "^":
            y -= 1
        elif move == "v":
            y += 1
        elif move == "<":
            x -= 1
        elif move == ">":
            x += 1
        cleaned.add((x, y))

    (Path(__file__).parent / "answer.txt").write_text(str(len(cleaned)))


if __name__ == "__main__":
    main()
