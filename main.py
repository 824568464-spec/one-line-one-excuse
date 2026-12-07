#!/usr/bin/env python3
"""One Line, One Excuse.

Writes one funny sentence excusing a game studio delaying its biggest
game again, to /output/entry.txt.
"""

ENTRY = (
    "Our audio lead, Marcus, spent 11 weeks perfecting one door creak, "
    "and on Tuesday the door filed a noise complaint against him — the "
    "game ships when the door signs the release form, due March 2027."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space.


def main():
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise SystemExit("entry fails the 1-200 character gate")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"({len(ENTRY)} chars) {ENTRY}")


if __name__ == "__main__":
    main()
