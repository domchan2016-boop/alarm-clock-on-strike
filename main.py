"""Entry for the make.fun bounty:
"Your Alarm Clock Went on Strike - One-Sentence Excuse"

Writes exactly one sentence to /output/entry.txt and prints it.
"""

from pathlib import Path

# The grievance is physical and specific: years of being slapped silent
# for nine more minutes. The strike is the clock finally granting every
# one of those requests at once, so the punchline lands on the last words.
LINE = (
    "After years of you slapping my snooze button and begging for nine "
    "more minutes, I finally said yes — to all of them at once."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
