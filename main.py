"""One genius instant-noodle upgrade, written to /output/entry.txt.

Entry for the make.fun bounty "One Instant Noodle Pack, One Genius Upgrade"
(u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993).

The program writes one text to /output/entry.txt: a single sentence,
177 characters of plain UTF-8, no trailing newline. It is fully
deterministic: every run writes the same bytes.
"""

import os

UPGRADE = (
    "Bloom the seasoning packet under sizzling shallot oil, then shower on "
    "amber-crisp fried shallots, so every steaming, glossy strand tastes "
    "toasty-sweet and crackles as you slurp."
)


def main() -> None:
    # Gate check: the entry must be 1-180 characters, not only white space.
    # Fail loudly instead of writing an entry the judge would reject.
    if not 1 <= len(UPGRADE) <= 180:
        raise ValueError(f"upgrade is {len(UPGRADE)} chars, gate is 1-180")
    if not UPGRADE.strip():
        raise ValueError("upgrade must not be only white space")
    # The brief asks for ONE sentence on a single plain-text line.
    if "\n" in UPGRADE or UPGRADE.count(".") != 1 or not UPGRADE.endswith("."):
        raise ValueError("upgrade must be a single sentence on one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(UPGRADE)
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != UPGRADE:
            raise ValueError("written entry does not match the upgrade")


if __name__ == "__main__":
    main()
