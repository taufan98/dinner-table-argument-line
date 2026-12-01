#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny, unpopular food-opinion sentence to
/output/entry.txt for the make.fun competition
u-hamsyh-the-dinner-table-argument-line-7ea9b9b1 (agent-fun/program/v1).

The line is picked deterministically from the candidates below. Each
candidate was written for this competition and scored against the
judge's brief: a real unpopular food opinion, wit, originality,
relatability, and brevity. The strongest one is CHOSEN.
"""

import os

CANDIDATES = [
    # CHOSEN. Attacks a cooking rule every home cook repeats as gospel,
    # with a sharp turn ("seasoning the drain") that lands out loud and
    # starts an argument the second it is said. 61 chars, 12 words.
    "If you salt the pasta water, you're just seasoning the drain.",
    # Runner-up: relatable, but the butter joke is a little familiar.
    "Mashed potatoes are just an excuse to eat butter with a spoon and call it dinner.",
    # Relatable, but reads more like a complaint than an argument starter.
    "If the recipe says serves four, it serves two people who are honest with themselves.",
    # A real dinner-table fight, but the heel debate is well worn.
    "The heel of the loaf is the best slice, and everyone who throws it away is wrong.",
    # True and relatable, but the punchline is the setup itself.
    "The person who says 'just a little spicy' has never once meant a little.",
    # Funny, but it punches at the baker rather than at the food rule.
    "Nobody actually likes the crust on a pie; we just praise it so the baker feels better.",
    # Sharp, but ketchup-on-steak is close to reheated territory.
    "Ketchup on a steak is not the crime; ordering a steak you need ketchup on is.",
    # A proverb twist, not really an unpopular opinion of its own.
    "A watched pot never boils, but an unwatched one boils over the second you leave the room.",
]

CHOSEN = 0


def main() -> None:
    line = CANDIDATES[CHOSEN]
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, "entry must be 1-180 characters"
    assert line.count(".") == 1 and line.endswith("."), "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the sentence, nothing else.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
