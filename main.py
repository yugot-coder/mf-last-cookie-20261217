#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout.

Prints exactly one line: the funniest excuse for eating the last
Christmas cookie (well under the 120-character limit).
"""

LINE = (
    "In my defense, it had my name in red-and-green icing. "
    "That I wrote. Five minutes ago."
)


def main() -> None:
    # The excuse lands in three beats: label, confession, timing.
    assert len(LINE) <= 120
    print(LINE)


if __name__ == "__main__":
    main()
