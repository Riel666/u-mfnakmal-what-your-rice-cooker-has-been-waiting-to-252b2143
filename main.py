#!/usr/bin/env python3
"""Write one line of plain text to /output/entry.txt.

The line is written as the rice cooker would say it after years of watching its person from the counter: it has noticed the nightly pattern — cook at six, eat at nine, alone — and keeps the rice warm till midnight anyway, because someone in the house should wait up for them.

139 characters, inside the competition gate of 1-140 characters, plain
UTF-8 text, single line, no trailing newline. Python 3, standard library
only, no network.
"""

import os

LINE = """You cook at six, eat at nine, alone, every night. I keep the rice warm till midnight anyway — someone in this house should wait up for you."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
