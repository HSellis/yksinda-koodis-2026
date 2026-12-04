from pathlib import Path


input_path = Path(__file__).with_name("input.txt")
output_path = Path(__file__).with_name("answer.txt")

total_seconds = 0
for duration in input_path.read_text().split():
    parts = [int(part) for part in duration.split(":")]
    if len(parts) == 2:
        minutes, seconds = parts
        total_seconds += minutes * 60 + seconds
    else:
        hours, minutes, seconds = parts
        total_seconds += hours * 3600 + minutes * 60 + seconds

hours, remainder = divmod(total_seconds, 3600)
minutes, seconds = divmod(remainder, 60)
output_path.write_text(f"{hours}:{minutes:02d}:{seconds:02d}")
