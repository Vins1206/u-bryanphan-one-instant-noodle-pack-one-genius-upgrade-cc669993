#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single mouth-watering sentence -- the one best real-world
upgrade for a packet of instant noodles -- to /output/entry.txt.

Pure standard library; no network, no input files, no dependencies.
"""

ENTRY = (
    "Melt a knob of miso butter into the steaming broth until it turns "
    "cloudy, salty and impossibly rich, like a ramen shop's best-kept secret."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space. Fail loudly here rather than
    # shipping an invalid entry.
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise ValueError("entry must be 1-180 non-blank characters")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
