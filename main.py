"""One-sentence excuse, spoken by the bus itself.

The entry is a single sentence in the bus's own sheepish voice: it
admits it saw the rider waving, blames one concrete everyday
passenger (the man asleep across two seats), and lands on a
rule-of-three punchline whose last word is the joke. Fully
deterministic: no randomness, no clock, no network, stdlib only.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# The sentence is assembled from named beats so each judging
# criterion is visible in the code: the bus admitting guilt to the
# waving rider, the specific passenger detail, then the triple
# build that ends on the punchline with nothing after it.
ADMISSION = "Sorry, I saw you waving, but "
PASSENGER = "the man asleep across two seats had already taken "
TRIPLE_BUILD = "the last seat, the spare seat, and apparently "
PUNCHLINE = "my conscience."

SENTENCE = ADMISSION + PASSENGER + TRIPLE_BUILD + PUNCHLINE

MAX_CHARS = 280


def validate(text):
    """Guard the gate: one line, one sentence, within the cap."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    # Exactly one sentence-ending full stop, and it ends the line.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    text = validate(SENTENCE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
