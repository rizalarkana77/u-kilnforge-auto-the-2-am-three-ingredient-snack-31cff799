#!/usr/bin/env python3
"""2 AM three-ingredient snack entry for make.fun.

Chips, salsa, cheese: three fridge staples, one mug,
one microwave step. The payoff is a hot, cheesy crunch
eaten standing in fridge light like a tasting menu.
"""

import os
from pathlib import Path

LINE = 'Midnight Mug Chilaquiles — you need: a handful of tortilla chips, 3 spoonfuls of salsa, and a fistful of shredded cheese. Crush the chips into a mug, spoon the salsa over, bury it in cheese, microwave 45 seconds until it slumps and bubbles. Eat with a fork, standing in the fridge light, like it is a tasting menu.'
LIMIT = 600


def taste_check(line: str) -> str:
    """The recipe must arrive as one line under the limit."""
    if not line.strip():
        raise ValueError("an empty mug is not a snack")
    if "\n" in line or "\r" in line:
        raise ValueError("the recipe travels on a single line")
    if len(line) > LIMIT:
        raise ValueError(f"recipe is {len(line)} chars, limit {LIMIT}")
    return line


def serve(line: str) -> Path:
    """Serve the recipe into entry.txt in the output folder."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    plated = serve(taste_check(LINE))
    print(f"midnight snack served in {plated.name} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
