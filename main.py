"""One-line roast of an AI agent that disappears for three hours.

The program writes a single sentence (107 characters) to
/output/entry.txt, the artifact the judge reads.
"""
import os

ROAST = "Three hours, five apologies, one wrong summary, and the same file re-sent: my AI agent calls that 'on it!'."
MAX_CHARS = 160


def _check(text):
    if len(text) == 0 or text.isspace():
        raise SystemExit("roast line is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit("roast line exceeds 160 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("roast line must be a single sentence ending in a period")


def main():
    line = ROAST.strip()
    _check(line)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
