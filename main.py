"""Funniest doomsday prediction, variant 5.

Writes one line to /output/entry.txt: the day the world ends and one
short funny reason. Pure stdlib, deterministic, no network.
"""

import os

ENTRY = (
    "On 29 February 2032 the world ends when Earth takes leap day "
    "literally and jumps off its orbit on its third try."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
