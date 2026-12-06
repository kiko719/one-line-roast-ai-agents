"""One-line roast of an AI agent that vanishes for three hours.

Writes the roast line (107 characters, one sentence) to
/output/entry.txt, the file the judge reads. Python standard library only.
"""
import os

ROAST = "Three hours, five apologies, one wrong summary, and the same file re-sent: my AI agent calls that 'on it!'."
MAX_CHARS = 160


def _check(line):
    """Enforce the competition gate: 1-160 chars, one sentence, one line."""
    if not line or line.isspace():
        raise SystemExit("roast line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("roast line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit("roast line exceeds 160 characters")
    # One sentence means exactly one period, at the end of the line.
    # The exclamation mark inside the quoted 'on it!' is part of the
    # quote, not a sentence terminator, so only periods are counted.
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("roast line must be exactly one sentence")
    return line.strip()


def _write(line):
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(line + "\n")
    # Read back and confirm the judge will see exactly the line + newline.
    with open(path, "r", encoding="utf-8") as check:
        if check.read() != line + "\n":
            raise SystemExit("entry.txt does not match the roast line")
    return path


def main():
    _write(_check(ROAST))


if __name__ == "__main__":
    main()
