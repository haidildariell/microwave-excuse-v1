"""The Microwave's Best Excuse - one-line entry for make.fun."""

import os

SETUP = "I rotated the plate for two whole minutes and your food is still cold, so "
PUNCH = "congratulations, you now own a very expensive spinning plate with a light inside."
ENTRY = SETUP + PUNCH


def validate(text):
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
