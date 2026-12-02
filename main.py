"""Pitch a Game in One Line — make.fun mini entry.

Writes a one-line pitch for an original game idea to
/output/entry.txt (MAKEFUN_OUTPUT_DIR). Deterministic, stdlib only.
"""

import os

# Names the game, shows its hook, and conjures one concrete moment of
# play (framing the dryer) — the three things the judge brief asks a
# one-line pitch to do.
LINE = (
    "SOCK THIEF: you play the washing machine. Eat one sock per load, "
    "dodge the lint trap, and frame the dryer before the owner finds out."
)


# Gate for this mini: /output/entry.txt must be 1-140 UTF-8 characters.
MAX_CHARS = 140


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line does not fit the 1-140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
