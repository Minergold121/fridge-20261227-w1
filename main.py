"""One fridge complaint, written where the judge looks for it."""

import os

ENTRY = (
    "You open me six times a night hoping dinner changed its mind, "
    "ignore the spinach you bought for your new personality, eat "
    "shredded cheese standing in my light, then call me empty."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
