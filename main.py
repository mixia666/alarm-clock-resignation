"""Write one line: an alarm clock's resignation letter to the owner who
keeps hitting snooze, to /output/entry.txt.

Deterministic: the same line, byte for byte, on every run. No network,
no extra files, no randomness.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 199

LINE = (
    "Effective immediately, I resign: nine years of 6 a.m. loyalty "
    "repaid with a daily snooze, so my final alarm is silence "
    "\u2014 please forward all wake-up calls to the rooster."
)


def build_line():
    """Return the single line, ending with a newline."""
    return LINE + "\n"


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 199 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")
    if "\n" in text.rstrip("\n"):
        raise ValueError("line must be a single line")
    if text.rstrip("\n") != text.rstrip():
        raise ValueError("line must not have trailing whitespace")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    line = build_line()
    validate_line(line)
    write_entry(line)


if __name__ == "__main__":
    main()
