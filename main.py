"""Entry for the make.fun bounty:
"Your Alarm Clock Went on Strike - One-Sentence Excuse"

Output contract
---------------
Running this module prints exactly one sentence to stdout and writes
that same sentence, followed by a single trailing newline, to
``/output/entry.txt``. Nothing else is printed or written.

Why this line works
-------------------
* Voice: the clock speaks for itself in the first person ("my snooze
  button", "I finally said yes"), so the excuse is the striker's own
  grievance rather than a narrator describing a strike.
* Specific detail: being slapped silent while its owner begs for the
  standard nine-minute snooze interval is a concrete, everyday abuse
  any alarm clock -- and any reader -- recognises.
* Punchline last: "yes" first sounds like surrender; only the closing
  words, "to all of them at once", reveal the strike -- every deferred
  request granted simultaneously.

The guards below enforce the one-line / one-sentence / exact-length
contract before anything is written, so an accidental edit to ``LINE``
fails loudly instead of silently producing an invalid entry.
"""

from pathlib import Path

# Keep this sentence exactly as written: it is the submitted entry.
LINE = "After years of you slapping my snooze button and begging for nine more minutes, I finally said yes — to all of them at once."

# The entry's known length; a mismatch means LINE was edited.
EXPECTED_LENGTH = 124

OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Raise ValueError with a clear message if ``line`` breaks the contract."""
    if not line.strip():
        raise ValueError("Entry must not be empty.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be exactly one line (no line breaks).")
    if line != line.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    terminal_marks = sum(line.count(mark) for mark in ".!?")
    if terminal_marks > 1:
        raise ValueError(
            "Entry must be exactly one sentence; "
            f"found {terminal_marks} terminal punctuation marks."
        )
    if len(line) != EXPECTED_LENGTH:
        raise ValueError(
            f"Entry must be exactly {EXPECTED_LENGTH} characters; "
            f"got {len(line)}. LINE was probably edited by accident."
        )
    if terminal_marks != 1 or not line.endswith("."):
        raise ValueError(
            "Entry must be exactly one sentence ending in a single period."
        )


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")

    # Read back and confirm the file holds exactly the validated line.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise RuntimeError(
            f"Output file {OUTPUT_PATH} does not contain exactly the "
            "validated entry followed by one newline."
        )
    print(LINE)


if __name__ == "__main__":
    main()
