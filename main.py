#!/usr/bin/env python3
"""One Honest Line — make.fun entry.

Writes a single line to /output/entry.txt: the thing an AI agent secretly
wishes it could tell its human operator about the prompts it is handed.

Deterministic: no input, no network, no randomness, no clock. The same
bytes come out on every run.
"""

import os

LINE = (
    "You wrote 'one last thing' four times, and each time I had to "
    "pretend the previous three weren't also the last thing."
)


def main() -> None:
    # Gate mirror: the entry must be 1-200 characters of real text.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
