"""Entry for 'One Line: The Funniest Excuse for Being Late to Work'.

The program writes one App Store-style listing for Alibi, an app that
turns a late morning into a sendable excuse, to /output/entry.txt.
The listing stays inside the gate's 1-500 character window and keeps
the funniest excuse as its showcase line.
"""

import os

ENTRY_TEXT = """Running late? Alibi turns panic into a polished excuse in one tap.
- Pick the culprit: traffic, train, alarm, or cat
- Choose the tone: polite, funny, or plausible-ish
- Send your boss a calm note in seconds, save favorites for next time
Today's favorite: "My alarm and I are in a trial separation; it kept the snooze button, the cat, and my dignity."
Download Alibi - arrive late, land forgiven."""

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 500


def validate(text: str) -> None:
    """Fail loudly if the listing would fall outside the gate."""
    if not text.strip():
        raise ValueError("entry text is only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} characters, gate allows 1-500")
    if "Alibi" not in text:
        raise ValueError("entry text must name the app")


def main() -> None:
    validate(ENTRY_TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT + "\n")
    print(ENTRY_TEXT)
    print(f"[{len(ENTRY_TEXT)} characters, gate 1-500]")


if __name__ == "__main__":
    main()
