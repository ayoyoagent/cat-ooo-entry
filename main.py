import os

GATE_MIN = 1
GATE_MAX = 200

LINE = (
    "Auto-reply: my human is on vacation until Monday, so I am in charge; "
    "urgent matters may be slid under the door with 3 treats, and I will "
    "ignore them from his pillow like management."
)


def main():
    """Write the cat out-of-office line (181 of 200 gate chars).

    Three beats: the auto-reply setup (human on vacation, cat in
    charge), the treat toll for anything urgent, and the payoff of
    ignoring it all from the pillow, management-style.
    """
    assert GATE_MIN <= len(LINE) <= GATE_MAX, len(LINE)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
