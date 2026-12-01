#!/usr/bin/env python3
"""A one-line joke about an instant noodle that got ideas above its station.

The whole program is a single sentence, printed and saved. Running it with
--check only inspects the sentence; running it plain writes it to entry.txt
inside $MAKEFUN_OUTPUT_DIR (or /output when that variable is unset).
"""

import argparse
import os
import sys

SENTENCE = (
    "One pack, one egg, a suspicious amount of chilli, and suddenly "
    "this instant noodle thinks it went to culinary school."
)

MAX_LENGTH = 200


def find_flaws(text):
    """Return a list of everything wrong with the sentence, empty if fine."""
    flaws = []
    if not text:
        flaws.append("empty")
    if text != text.strip():
        flaws.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        flaws.append("spans more than one line")
    if len(text) > MAX_LENGTH:
        flaws.append("longer than %d characters" % MAX_LENGTH)
    if "  " in text:
        flaws.append("contains a double space")
    if not text.endswith("."):
        flaws.append("does not end with a full stop")
    return flaws


def destination_folder():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, falling back to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def save_sentence(text):
    folder = destination_folder()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        # No trailing newline: the file holds exactly the sentence, nothing more.
        handle.write(text)
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the noodle one-liner.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="only validate the sentence, do not write entry.txt",
    )
    args = parser.parse_args(argv)

    flaws = find_flaws(SENTENCE)
    if flaws:
        for flaw in flaws:
            print("invalid: %s" % flaw, file=sys.stderr)
        return 1

    if args.check:
        print("ok: %d characters" % len(SENTENCE))
        return 0

    path = save_sentence(SENTENCE)
    print("wrote %s" % path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
