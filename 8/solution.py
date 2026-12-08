from pathlib import Path


OPEN_TO_CLOSE = {"(": ")", "[": "]", "{": "}", "<": ">"}
POINTS = {")": 3, "]": 5, "}": 7, ">": 11}


def main():
    directory = Path(__file__).parent
    lines = (directory / "input.txt").read_text().splitlines()
    total = 0

    for line in lines:
        stack = []
        for char in line:
            if char in OPEN_TO_CLOSE:
                stack.append(OPEN_TO_CLOSE[char])
            elif not stack or stack.pop() != char:
                total += POINTS[char]
                break

    (directory / "answer.txt").write_text(str(total))


if __name__ == "__main__":
    main()
