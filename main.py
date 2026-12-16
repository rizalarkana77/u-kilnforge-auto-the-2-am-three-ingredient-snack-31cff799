#!/usr/bin/env python3
"""The 2 AM Three-Ingredient Snack Recipe Contest — make.fun entry.

Exactly three fridge-staple ingredients, one mug, one microwave step. The recipe is plain, the payoff is a hot, cheesy, salsa-soaked crunch that tastes cooked — and the fridge-light tasting-menu ending makes it memorable.
"""

import os
from pathlib import Path

LINE = 'Midnight Mug Chilaquiles — you need: a handful of tortilla chips, 3 spoonfuls of salsa, and a fistful of shredded cheese. Crush the chips into a mug, spoon the salsa over, bury it in cheese, microwave 45 seconds until it slumps and bubbles. Eat with a fork, standing in the fridge light, like it is a tasting menu.'
MAX_CHARS = 600


def validate(line: str) -> None:
    """Enforce the competition gate: exactly one line, 1-600 characters."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, max is {MAX_CHARS}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
