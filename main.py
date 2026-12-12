#!/usr/bin/env python3
"""Write the loading-screen tip entry to /output/entry.txt (stdlib only)."""
import os

ENTRY = "Tip: Buy a plunger before you need one; buying it mid-emergency is a confession."


def main():
    # Gate guard: one sentence, <=25 words, 1-160 chars.
    assert 1 <= len(ENTRY) <= 160
    assert len(ENTRY.split()) <= 25
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
