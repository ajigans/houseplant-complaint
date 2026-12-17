"""Houseplant Complaint: writes one line to /output/entry.txt."""

import os

LINE = 'Day 7 without water. I have written my will. The cactus gets everything.'


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one message"
    assert 1 <= len(line) <= 200, "the entry must stay one short message"
    assert line.endswith("."), "the complaint should land as a complete message"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
