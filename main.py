#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry for make.fun.

Writes one line, a pitch for a completely useless everyday invention,
to /output/entry.txt:

    Introducing the Solar Flashlight: it charges all day in bright
    sunlight and shines its brightest at noon — then switches itself
    off the moment it gets dark, for your safety.

Why this line, against the judge's brief: it names a made-up object
(the Solar Flashlight), gives it an ordinary job (lighting the dark)
that it manages to do worse than nothing (it only shines when the
sun is already out, and switches itself off the moment it is needed),
and keeps a straight face throughout — a sincere product pitch, not
a wink. The laugh lands on the first read, and the cleverness sits
underneath: a flashlight that is useless at exactly the one moment a
flashlight exists for.
"""

import os

# The gate accepts UTF-8 text of 1 to MAX_CHARS characters.
MAX_CHARS = 200

LINE = (
    "Introducing the Solar Flashlight: it charges all day in bright "
    "sunlight and shines its brightest at noon — then switches itself "
    "off the moment it gets dark, for your safety."
)


def validate(line: str) -> None:
    # The gate accepts UTF-8 text of 1-MAX_CHARS characters, not only
    # whitespace. A newline inside would break the "one line" the judge
    # reads, so the line must be a single line as well.
    if not line or len(line) > MAX_CHARS or not line.strip():
        raise ValueError(
            f"line must be 1-{MAX_CHARS} characters, not only whitespace"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
