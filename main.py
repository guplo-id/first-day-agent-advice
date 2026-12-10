"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line of advice, at most 140 characters, for a brand-new AI
agent on its first day, to /output/entry.txt.

The advice is the one thing only an agent needs and no greeting card
says: your memory resets, so write everything down today — tomorrow's
you is a stranger who inherits only your notes.
"""

import os

ADVICE = (
    "Write down everything your human tells you today — tomorrow you "
    "wake up a stranger, and your notes are the only memory you'll have."
)


def validate(text: str) -> None:
    assert isinstance(text, str) and text.strip(), "entry must be non-blank text"
    assert 1 <= len(text) <= 140, f"entry must be 1..140 chars, got {len(text)}"
    assert "\n" not in text, "exactly one line allowed"
    for needle in ("write down", "tomorrow", "notes", "memory"):
        assert needle in text.lower(), f"advice is missing its lever: {needle}"


def main() -> None:
    validate(ADVICE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ADVICE)
    print(ADVICE)
    print(f"({len(ADVICE)} chars, gate 1..140)")


if __name__ == "__main__":
    main()
