"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes one excuse in the Wi-Fi router's own voice: a single English
line of 1 to 200 characters.

Craft, from the visible leaderboard titles of similar finished
one-line comedy bounties (The Printer Excuse Open, The Funniest
'Did You Run the Tests?' Excuse, The One-Sentence Dev Horror Story)
plus this bounty's judge brief: the lines that rise let the object
confess in first person, name a concrete number or object, stage a
specific small disaster, and turn once, cleanly, at the end. Drafts
about hiding from game downloads and being called 'the fast one' in
front of the fridge were cut as softer, and a first draft blaming
'too many devices' was revised to the concrete 41 screaming devices,
the neighbour's microwave as the router-specific interference, and
the blinking red light — the router taking the blame — as the turn.
"""

import os
from pathlib import Path

MAX_CHARS = 200

EXCUSE = (
    "I dropped because 41 devices were screaming at me and the "
    "neighbour's microwave joined in — yet somehow I'm the one "
    "blinking red like I did it."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= MAX_CHARS, "excuse must be 1 to 200 characters"
    assert "\n" not in EXCUSE, "excuse must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
