#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes one line (at most 159 characters): the funniest review a cat would
leave for its human, written as if rating a hotel, to /output/entry.txt
(or output/entry.txt when /output is not writable).
"""

import os

ENTRY = "★★☆☆☆ — The minibar (my kibble bowl) was refilled late, the bed was already mine, and the staff keep calling it 'their' couch."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 159 characters,
# not only white space. The review rates the human as a hotel: the minibar
# is the kibble bowl, the bed was already the cat's, and the staff (humans)
# dare to call the couch theirs. Two stars lost to a late minibar refill
# and the couch dispute. No knocked glass, no 3am feeding, no cardboard
# box — the angle is the minibar and the disputed couch.
assert 1 <= len(ENTRY) <= 159, "entry outside the sealed 1-159 char gate"
assert ENTRY.strip() == ENTRY and "\n" not in ENTRY, "entry must be one line"


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
