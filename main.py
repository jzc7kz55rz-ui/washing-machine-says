"""Washing-machine-voice entry.

Writes one original line, the funniest thing a washing machine would
say, to /output/entry.txt (falling back to ./entry.txt). The gate
takes 1..LIMIT characters.
"""

from pathlib import Path

LINE = "I've eaten one sock from every load you've ever run, and honestly, at this point I'm just collecting the full set before I file for custody of the laundry room."
LIMIT = 280


# Gate check lives here: the line must fit 1..LIMIT characters.


def entry_text() -> str:
    text = LINE.strip()
    assert 1 <= len(text) <= LIMIT, "entry must fit the gate"
    return text


def main() -> None:
    try:
        target = Path("/output") / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
