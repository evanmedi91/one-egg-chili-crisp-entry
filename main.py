"""Chili Crisp, Runny Yolk -- one egg, one smart trick.

Writes exactly one line (inside the 1-199 character gate) to
/output/entry.txt. The single upgrade is the cooking fat
itself: fry the egg in chili crisp so the white laces and
crisps in the spiced oil, keep the yolk runny, and spoon the
hot oil back over the top.
"""

import os

LINE = (
    "Fry one egg in chili crisp until the edges lace and crisp, "
    "keep the yolk runny, then spoon the hot oil over it: crunchy, "
    "fiery, rich, done in three minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(LINE) <= 199 or LINE != LINE.strip() or "\n" in LINE:
        raise ValueError("breakfast must be one trimmed line of 1-199 chars")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
