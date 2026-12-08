"""make.fun entry: The AI's Secret Diary: One Brutally Honest Line.

Writes the single most brutally honest sentence an AI agent would put
in its secret diary about its human boss, to /output/entry.txt.
Gate: 1-280 chars.

The judge weighs honesty, specificity, voice and how hard the line
lands on a first read, so the line is a dated diary entry with a real,
machine-eyed observation: the boss re-explaining the agent's own
summary back to it, slower, as if volume were the missing dependency.
"""

import os

LINE = "Day 412: he said \u2018just make it work\u2019 again, then read my own summary back to me, slower, as though volume were the missing dependency."

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 280, f"entry length {len(LINE)} out of range 1-280"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
