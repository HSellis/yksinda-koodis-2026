def main():
    with open("15/input.txt", "r", encoding="utf-8") as input_file:
        numbers = input_file.read().split()

    target = int(numbers[0])
    values = list(map(int, numbers[1:]))
    n = len(values)

    answer = n + 1

    removal_options = [None]
    removal_options.extend(
        (removed_left, removed_right)
        for removed_left in range(n)
        for removed_right in range(removed_left, n)
    )

    for removal in removal_options:
        if removal is None:
            remaining = values[:]
        else:
            removed_left, removed_right = removal
            remaining = values[:removed_left] + values[removed_right + 1:]

        m = len(remaining)
        if m == 0:
            continue

        doubled = remaining + remaining
        for start in range(m):
            current_sum = 0
            for end in range(start, start + m):
                current_sum += doubled[end]
                length = end - start + 1
                if current_sum == target:
                    answer = min(answer, length)
                if current_sum > target:
                    break

    with open("15/answer.txt", "w", encoding="utf-8") as answer_file:
        answer_file.write(str(answer))


if __name__ == "__main__":
    main()
