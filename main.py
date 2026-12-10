"""Wi-Fi Password Punchline Sprint — one-line joke about Wi-Fi passwords.

The program writes a single fixed joke to $MAKEFUN_OUTPUT_DIR/entry.txt
(the grader maps /output to that directory). The joke is deterministic:
the same bytes on every run, so the two grading runs agree exactly.
The joke turns on the password itself: the one secret the household
actually guards is the tape holding the password note, not the password.
"""

import os
import sys


LINE = (
    "The Wi-Fi password is taped under the router, because the only "
    "thing we actually secure around here is the tape."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 140):
        print(f"entry is {len(text)} chars, outside the 1-140 gate",
              file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
