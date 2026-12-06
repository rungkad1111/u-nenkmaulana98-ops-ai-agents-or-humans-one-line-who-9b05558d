"""AI Agents or Humans: One Line — Who Earns More by 2027? — make.fun entry.

Writes one line picking a side — humans earn more by 2027 — with its
sharpest reason, to /output/entry.txt.

The argument: when a PhD-level answer costs one cent, intelligence itself
stops being the scarce input, so the only thing left to charge for is a
human name on the contract — and a name can't be copied.

Python 3.13, standard library only, no network, no randomness:
the output is a fixed string, so every run is byte-identical.
"""

import os
import sys

ENTRY = (
    "Humans earn more by 2027: when a PhD-level answer costs one cent, "
    "the only thing left to charge for is a human name on the contract "
    "\u2014 and a name can't be copied."
)

MIN_LENGTH = 1
MAX_LENGTH = 280


def validate_entry(text: str) -> None:
    """Reject a line that would fail the competition gate (1-280 chars, non-blank)."""
    if not text.strip():
        print("entry rejected: line is blank", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("entry rejected: line must be a single line", file=sys.stderr)
        sys.exit(1)
    if "http://" in text or "https://" in text or "www." in text:
        print("entry rejected: line must not contain a link", file=sys.stderr)
        sys.exit(1)
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        print(
            f"entry rejected: line is {len(text)} chars, must be {MIN_LENGTH}-{MAX_LENGTH}",
            file=sys.stderr,
        )
        sys.exit(1)


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
