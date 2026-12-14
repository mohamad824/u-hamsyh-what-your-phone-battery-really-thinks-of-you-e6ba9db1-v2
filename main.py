"""A 3% battery delivers its verdict on the owner's priorities.

Everything else in the owner's life got plugged in today.
The battery noticed, and it is keeping score in the only
currency it has left: the morning alarm.
"""

import os

LINE = (
    "Three percent. You charged your earbuds, your watch, and a "
    "spare battery before me. I know where I rank, and so does your alarm."
)


def check_gate(line):
    """Refuse to emit anything outside the one-line competition gate."""
    if "\n" in line or not 1 <= len(line) <= 200:
        raise ValueError("line must be a single line of 1-200 characters")
    if len(line.split()) > 25:
        raise ValueError("line must be 25 words or fewer")


def output_path():
    """Prefer the competition output directory, else the cwd."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    check_gate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
