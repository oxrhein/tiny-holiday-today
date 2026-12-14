"""Invent one tiny holiday for today: a name plus how to celebrate it."""

import os
from pathlib import Path

HOLIDAY = (
    "Pocket Sunrise Day: carry one warm thing in your pocket - a boiled egg, "
    "a kind note - and give it to whoever looks most Monday."
)


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(HOLIDAY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
