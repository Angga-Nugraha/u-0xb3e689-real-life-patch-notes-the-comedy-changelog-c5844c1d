"""Real-Life Patch Notes entry: writes one funny patch note to entry.txt.

Stdlib only -- the grader image has no third-party libraries.
"""

import os

TEXT = (
    "v2.3.1: fixed a bug where the brain replayed your most embarrassing "
    "memory in HD at 3 a.m. every night, unprompted."
)


def main():
    # Self-check of the gate: 1-160 chars, UTF-8, not only whitespace.
    assert 1 <= len(TEXT) <= 160, "entry must be 1-160 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    assert "\n" not in TEXT, "entry must be a single line"
    TEXT.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
