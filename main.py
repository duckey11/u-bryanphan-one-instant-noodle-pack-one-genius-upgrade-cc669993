#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single sentence describing the one best real-world upgrade
that turns a packet of cheap instant noodles into a restaurant-grade
bowl, to /output/entry.txt. Deterministic, no network, no external reads.
"""

import os

SENTENCE = (
    "Whisk starchy noodle water into the seasoning oil "
    "until it turns into a glossy sauce clinging to all strands, "
    "and the cheap packet tastes like a midnight bowl of "
    "tonkotsu ramen."
)


def main() -> None:
    text = " ".join(SENTENCE.split())
    os.makedirs("/output", mode=0o755, exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
