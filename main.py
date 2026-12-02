"""Late Line, Big Laugh — Smart fridge lockout.

Entry for make.fun bounty u-adzinsyariif-late-line-big-laugh-5cda898d
("Late Line, Big Laugh").

Writes the winning draft (D1 from candidates.md — it cleared the local
duel bar at 0.78 draft-first / 0.80 draft-second against five reconstructed
rival archetypes; see duels.md) to /output/entry.txt.

One line, 119 characters, inside the 1-140 character gate.
"""

import os

LINE = (
    "Sorry I'm late \u2014 my smart fridge locked me out for eating "
    "ice cream at 2 a.m., and I've been negotiating with it since."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote /output/entry.txt ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
