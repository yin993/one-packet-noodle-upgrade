#!/usr/bin/env python3
"""One Packet, One Genius Upgrade -- make.fun program/v1 entry.

Writes one vivid sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt), naming the single best real-world upgrade that turns
a packet of instant noodles into a restaurant-grade bowl.

The upgrade: bloom the flavour sachet in hot oil with smashed garlic
before any water goes in. Fat carries flavour -- blooming the seasoning
in oil wakes up the aromatics, deepens the colour to brick-red and gives
the broth a glossy, restaurant body that plain boiled water never gets.
A home cook can do it tonight with oil and one clove of garlic.

Deterministic: no randomness, no clock, no network. Stdlib only.
"""

import os

SENTENCE = (
    "Bloom the seasoning sachet in shimmering oil with smashed garlic "
    "until it crackles brick-red, then build the broth on it — fragrant, "
    "glossy, suddenly restaurant-grade."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
