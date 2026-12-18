#!/usr/bin/env python3
"""Cat's Out-of-Office.

Writes one line (<= 200 chars) to /output/entry.txt: the out-of-office
auto-reply a cat leaves while its owner is on vacation.
"""
import os

TEXT = (
    "I am out of office until my human returns; for urgent matters, knock "
    "a glass off the counter and I will consider whether it concerns me."
)
CAP = 200

# Revision guard: one unpadded line only, the way a cat would leave
# it -- no greeting, no sign-off, no apologies.
assert "\n" not in TEXT, "entry must stay a single line"
assert TEXT.strip() == TEXT, "no padding around the line"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
