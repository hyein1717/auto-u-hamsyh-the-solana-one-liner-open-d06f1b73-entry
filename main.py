#!/usr/bin/env python3
"""The Solana One-Liner Open.

Writes a single line of copy (170 characters) pitching Solana to someone
who has never used the network, to /output/entry.txt.

The line names something real the network does well (a payment settling in
about 400 milliseconds for less than a cent), inside one observed scene --
paying for coffee -- with one twist (the receipt beats the barista's
sentence) and a quotable punchline at the end. No coin, no price, no
promised return: the pitch is the network itself.

Design notes: the scene is deliberately ordinary -- a coffee counter, not a
trading floor -- so a reader who has never used Solana can picture it
instantly. The twist works by racing two familiar clocks against each other:
a human sentence that gets cut off mid-word versus a settlement that is
already done. The punchline then reframes that speed as the payoff, calling
the result "the internet, finally on time" so the technical claim lands as
a memorable line rather than a spec sheet.
"""

import os

LINE = (
    "I paid for coffee on Solana and the receipt printed before the "
    "barista finished saying 'have a nice\u2014\u2019 \u2014 400 milliseconds, "
    "less than a cent: the internet, finally on time."
)


def main() -> None:
    # Gate: the entry must be 1-200 characters (this line is 170).
    assert 1 <= len(LINE) <= 200, f"entry length {len(LINE)} out of range"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
