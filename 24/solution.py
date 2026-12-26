from pathlib import Path

base = Path(__file__).resolve().parent
text = (base / "input.txt").read_text(encoding="utf-8")
(base / "answer.txt").write_text(text.rstrip("\r\n")[::-1], encoding="utf-8")
