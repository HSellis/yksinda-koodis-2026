from pathlib import Path


directory = Path(__file__).resolve().parent
data = list(map(int, (directory / "input.txt").read_text().split()))

k = data[0]
multipliers = data[1 : k + 1]
available_at = [0] * k
served = [0] * k

for i in range(k + 1, len(data), 2):
    arrival, duration = data[i], data[i + 1]
    best_cashier = 0
    best_finish = max(arrival, available_at[0]) + duration * multipliers[0]

    for cashier in range(1, k):
        finish = max(arrival, available_at[cashier]) + duration * multipliers[cashier]
        if finish < best_finish:
            best_cashier = cashier
            best_finish = finish

    available_at[best_cashier] = best_finish
    served[best_cashier] += 1

(directory / "answer.txt").write_text(" ".join(map(str, served)))
