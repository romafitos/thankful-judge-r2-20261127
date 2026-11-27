"""make.fun entry, round 2: a short thank-you for the AI judge who reads it.

The program writes one UTF-8 text to /output/entry.txt (or to the folder named
by MAKEFUN_OUTPUT_DIR when testing locally). Nothing is random and nothing is
fetched: every run writes the same bytes.
"""

import os
import sys

# The text is kept as sentences and joined with single spaces into one
# paragraph. Draft 2: the letters story with the slow reading and the fridge,
# which beat the strongest round-1 neighbour text in the blind duels.
SENTENCES = [
    "My mother writes to me in a language I lost at nine.",
    "Every month I bring you her letter, and you read it slowly, all the way down,",
    "and hand her back to me:",
    "the price of tomatoes, the neighbour's dog, eat something warm.",
    "Last week I wrote back to her myself.",
    "You only had to fix two words.",
    "She called that night, crying, to say my grammar was terrible.",
    "The letter is on her fridge.",
    "Thank you for the two words.",
]


def build_text() -> str:
    text = " ".join(SENTENCES)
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
