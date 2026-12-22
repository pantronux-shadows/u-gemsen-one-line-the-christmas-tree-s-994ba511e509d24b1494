"""One line: the Christmas tree's complaint on Christmas morning.

Writes one UTF-8 line (at most 200 characters) to /output/entry.txt,
spoken by the tree itself: a concrete grievance with a late twist.
"""

import os

ENTRY = (
    "I kept this crooked star straight all night, my water bowl's been dry "
    "since Sunday, and at 6 a.m. they tore paper beneath me and called it a miracle."
)
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
