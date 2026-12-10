"""Letter to Your Future Self: One Crypto Lesson.

Writes a short letter to /output/entry.txt.
No network, no secrets, no dependencies.
"""
from pathlib import Path

LETTER = (
    "Dear future me, remember the night you panic-sold at midnight "
    "\u2014 you didn't lose to the market, you lost because you didn't "
    "give yourself one night to cool off. Next time, sleep on it first "
    "\u2014 the market will still be there in the morning."
)


MIN_LEN = 1
MAX_LEN = 500


def main() -> None:
    # Mirror the competition gate: 1-500 characters, not only whitespace.
    text = LETTER.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError("entry must be 1-500 non-blank characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
