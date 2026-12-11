#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Crispy smashed potatoes: boil 1.5 lb baby potatoes 15 min, smash, "
    "sear in 3 tbsp butter in a screaming-hot pan until shatter-crisp, "
    "shower 1/4 cup parmesan."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
