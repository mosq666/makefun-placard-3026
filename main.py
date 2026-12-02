"""
make.fun entry: placard-3026

Writes the one-line entry to /output/entry.txt.
"""

import os

# Chosen because a toaster read as a ritual shrine makes 2026 look charmingly alien.
ENTRY = "Toaster (c. 2026): a shrine where humans sacrificed bread each morning, hoping it would return warmer and more confident."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
