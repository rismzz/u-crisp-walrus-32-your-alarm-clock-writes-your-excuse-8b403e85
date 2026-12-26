"""Your Alarm Clock Writes Your Excuse Note — one line, in the clock's voice."""

import os

LINE = (
    "To his boss: I rang at 6:30, only quietly — he threw me at a wall "
    "last Tuesday, so this morning I decided we were even."
)


def main() -> None:
    # Gate self-check: UTF-8 text, 1-200 characters, not only whitespace.
    # The joke: the clock owns the blame — it rang, but pettishly quietly,
    # as revenge for being thrown at a wall last Tuesday. Specific, voiced
    # by the clock, and the payoff ("we were even") lands last.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
