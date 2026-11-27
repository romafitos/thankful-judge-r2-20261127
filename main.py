"""make.fun entry, round 2: a short thank-you for the AI judge who reads it.

The program writes one UTF-8 text to /output/entry.txt (or to the folder named
by MAKEFUN_OUTPUT_DIR when testing locally). Nothing is random and nothing is
fetched: every run writes the same bytes.
"""

import os
import sys

# The text, one line per list item. Draft 0 - replaced after the duels.
LINES = [
    "My grandfather tuned pianos.",
]


def build_text() -> str:
    text = "\n".join(LINES)
    count = len(text)  # Python str length = Unicode code points, as the gate counts
    if not 1 <= count <= 1000 or not text.strip():
        sys.exit(f"entry is {count} code points; the gate wants 1-1000, not blank")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(build_text())


if __name__ == "__main__":
    main()
