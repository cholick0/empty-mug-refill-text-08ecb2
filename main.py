"""Empty Mug, 3 PM: write one refill text to /output/entry.txt."""

import os

TEXT = (
    "Hi, it's your mug. 3 PM, I'm empty, and you've read that email "
    "four times. One afternoon refill and I'll swear the first "
    "three were research."
)


def main() -> None:
    # Gate self-check: 1 to 159 characters, not only whitespace.
    assert 1 <= len(TEXT) <= 159, len(TEXT)
    assert TEXT.strip() == TEXT and TEXT.strip()
    # Keep an existing output folder (grader mounts it); never delete it.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
