#!/usr/bin/env python3
"""Entry: writes the entry text to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout. The joke personifies Wi-Fi as a grandson, then lands the classic grandma marriage question on a router."""
import os

ENTRY = "Grandma calls the Wi-Fi 'the invisible grandson': he visits daily, never eats, and she still asks when he will marry."
MAX_CHARS = 140


def validate(text: str) -> int:
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    return len(text)


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
