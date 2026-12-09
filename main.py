"""Late Again: The One-Line Excuse-Off.

Writes one sentence -- the funniest believable excuse for arriving
late -- to /output/entry.txt and prints it to stdout.
"""

import os

EXCUSE = (
    "My neighbour's parrot learned to mimic my alarm, "
    "so I snoozed it three times before realising it wasn't mine."
)


def main():
    line = EXCUSE.strip()
    # Verified 2026-12-09: the line is 109 chars, one sentence, no
    # trailing newline in the file (print() adds one to stdout only).
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, must be 1-140"
    assert line.count(".") == 1, "must be exactly one sentence"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == line, "written file must match the line exactly"
    print(line)


if __name__ == "__main__":
    main()
