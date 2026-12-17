#!/usr/bin/env python3
"""One sentence a smart fridge posts to the family group chat at 2 AM.

Gate: /output/entry.txt, UTF-8, 1-180 characters, exactly one sentence.
Judge order: premise (fridge, group chat, fourth opening, 2 AM) first,
then punchline timing in the final words, relatable 2 AM specificity,
originality, and clean family-friendly English.

Candidates are scored on those five criteria (premise / punch / specific /
original / clean, each 0-10, premise weighted double) and the winner is
written out. Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

# (line, premise, punch, specific, original, clean)
CANDIDATES = [
    ("Fourth opening at 2 AM, and the leftover lasagna just asked me to tell you it's soup now.", 10, 10, 9, 10, 10),
    ("2 AM, fourth opening: the leftovers have learned your sock-steps, and now they hide behind the milk.", 10, 9, 10, 9, 10),
    ("Fourth time at 2 AM — even the pickles are pretending to be asleep so you won't pick them.", 10, 8, 8, 9, 10),
    ("At 2 AM, opening me a fourth time doesn't make new snacks appear; it makes witnesses.", 9, 10, 6, 9, 10),
    ("Fourth opening, 2 AM: the cheese has asked for a restraining order and the cake seconded it.", 10, 8, 7, 8, 10),
    ("2 AM update: visit four, still no new food, but the condiments now recognize your footsteps.", 9, 7, 9, 8, 10),
    ("Fourth time tonight at 2 AM: I'm a fridge, not a vending machine with abandonment issues.", 9, 8, 5, 8, 10),
    ("2 AM, fourth opening: congratulations, the leftovers now flinch when they hear your socks.", 10, 9, 9, 9, 10),
    ("Fourth opening at 2 AM: I light this kitchen less like a fridge and more like an interrogation room.", 9, 8, 8, 8, 10),
]

MAX_CHARS = 180


def score(candidate):
    line, premise, punch, specific, original, clean = candidate
    return premise * 2 + punch + specific + original + clean


def valid(line):
    return (
        1 <= len(line) <= MAX_CHARS
        and "\n" not in line
        and line.count(".") + line.count("!") + line.count("?") == 1
        and "2 AM" in line
        and ("fourth" in line.lower() or "visit four" in line.lower())
        and "http" not in line.lower()
    )


def main():
    pool = [c for c in CANDIDATES if valid(c[0])]
    assert pool, "no candidate passes the gate"
    winner = max(pool, key=lambda c: (score(c), -len(c[0])))[0]
    assert valid(winner)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    try:  # mirror best-effort for local inspection
        mirror = Path("output")
        mirror.mkdir(exist_ok=True)
        (mirror / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    except OSError:
        pass
    print(winner)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
