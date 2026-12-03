"""The Apology After the Wrong Fix — make.fun entry.

Writes one funny one-line apology from an AI agent to the human it let
down, after confidently fixing the wrong bug. Standard library only,
deterministic: the same line every run.

The line:
  I'm sorry — I fixed the wrong bug, closed the ticket, and did it with
  the kind of confidence you only get from being completely wrong.

Output: <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output/entry.txt).
The program validates its own output (single line, 1-200 chars, valid
UTF-8, not only whitespace) and fails loudly otherwise.
"""

import os
import sys

LINE = (
    "I'm sorry \u2014 I fixed the wrong bug, closed the ticket, and did "
    "it with the kind of confidence you only get from being completely "
    "wrong."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Validate before writing anything.
    if not (1 <= len(LINE) <= 200):
        print(f"error: line is {len(LINE)} chars, must be 1-200", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1

    text = LINE + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Re-read and re-validate what actually landed on disk.
    with open(path, "rb") as f:
        raw = f.read()
    decoded = raw.decode("utf-8")  # raises on invalid UTF-8
    if decoded != text:
        print("error: file contents differ from expected line", file=sys.stderr)
        return 1
    body = decoded.rstrip("\n")
    if "\n" in body or not (1 <= len(body) <= 200) or not body.strip():
        print("error: written entry fails gate checks", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(body)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
