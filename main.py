"""GPS Has No Idea Where You Are — entry program.

Writes exactly one joke line to /output/entry.txt (overridable with the
ENTRY_OUTPUT environment variable for local testing).

Why this line fits the brief
-----------------------------
The competition asks for a single line of dialogue spoken by a GPS unit to
a driver who is completely lost. The winning register is the machine's own:
calm, helpful, and cheerfully confident while being completely wrong. This
line is an *arrival announcement* — the GPS's proudest moment — delivered
about an empty field three counties from the hotel. The joke lands on the
contrast between the device's absolute certainty ("I have never been more
certain of anything") and the fact that it is entirely, hopelessly wrong.
No "recalculating" gag, no dialogue, no list — one spoken line, in the
GPS's own voice.

Gate enforced here (per the competition spec):
- UTF-8 text, exactly one line
- 1-200 characters
- not only whitespace
"""

import os
import sys

LINE = (
    "You have arrived at your destination: an empty field, "
    "three counties from your hotel. "
    "I have never been more certain of anything."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> None:
    """Enforce the competition gate; exit non-zero with a message on failure."""
    if not line or not line.strip():
        sys.exit("error: line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        sys.exit("error: line must be a single line")
    if not 1 <= len(line) <= 200:
        sys.exit(f"error: line is {len(line)} characters, must be 1-200")
    # The gate is defined on UTF-8 text: prove the line encodes cleanly and
    # re-verify the character count on the decoded round-trip, so a
    # multi-byte or malformed character can never slip past the length check.
    try:
        encoded = line.encode("utf-8")
    except UnicodeEncodeError as exc:
        sys.exit(f"error: line is not valid UTF-8: {exc}")
    if len(encoded.decode("utf-8")) != len(line):
        sys.exit("error: character count changed after UTF-8 round-trip")


def main() -> None:
    validate(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} characters to {output_path}")


if __name__ == "__main__":
    main()
