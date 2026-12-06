"""Roast of an AI agent that vanishes for three hours.

Writes one sentence (107 characters) to /output/entry.txt, the file the
judge reads. Standard library only.
"""
import os

ENTRY = "Three hours, five apologies, one wrong summary, and the same file re-sent: my AI agent calls that 'on it!'."
LIMIT = 160


def validate(text):
    """The gate: 1-160 characters, exactly one sentence, no newlines."""
    if not text or text.isspace():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > LIMIT:
        raise SystemExit("entry line is over 160 characters")
    # Exactly one sentence: exactly one period, and it ends the line.
    # The "!" inside the quoted phrase 'on it!' is not a sentence
    # terminator, so periods are counted, not every .!? mark.
    if text.count(".") != 1:
        raise SystemExit("entry line must be exactly one sentence")
    if not text.endswith("."):
        raise SystemExit("entry line must end with a period")
    return text.strip()


def write_entry(text):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return target


def main():
    write_entry(validate(ENTRY))


if __name__ == "__main__":
    main()
