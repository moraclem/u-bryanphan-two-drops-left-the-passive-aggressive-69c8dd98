"""Write one passive-aggressive coffee machine note to /output/entry.txt."""

import os

NOTE = (
    "Marcus, lovely 9:04 brew: you tilted the pot to the light, admired "
    "the two drops, and left for standup. The kettle saw everything."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
