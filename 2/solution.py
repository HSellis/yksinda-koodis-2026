from pathlib import Path


input_path = Path(__file__).with_name("input.txt")
output_path = Path(__file__).with_name("answer.txt")

snow = 0
values = input_path.read_text().split()
for i in range(0, len(values), 2):
    temperature = int(values[i])
    amount = int(values[i + 1])
    if temperature <= 0:
        snow += amount
    else:
        snow = max(0, snow - 2 * temperature)

output_path.write_text(str(snow))
