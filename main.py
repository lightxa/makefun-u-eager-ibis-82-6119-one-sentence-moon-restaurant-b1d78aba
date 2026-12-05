"""One-Sentence Moon Restaurant Review (variant 1: THE BILL).

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt. Pure standard library, deterministic, no network.

The sentence commits to one fresh comic idea: the bill. The check
arrives at Earth prices for a thimble of food, with no refund for
the low gravity, so the diner paid a fortune to eat nothing.
"""

import os
import sys

# One sentence: verdict, complaint, atmosphere, bill, in one breath.
# 233 characters, one period, no setup, no second sentence.
REVIEW = (
    "Five stars for the view, one for the meal: grey dust under a "
    "black sky, soup lukewarm and weightless, and a bill at Earth "
    "prices for a thimble of food with no refund for the low "
    "gravity, so I paid a fortune to eat nothing here again."
)


def main() -> int:
    """Validate the sentence against the gate, then write it out."""
    text = REVIEW.strip()
    if not text:
        print("error: review is empty", file=sys.stderr)
        return 1
    if text != REVIEW:
        print("error: review has stray whitespace", file=sys.stderr)
        return 1
    if len(text) > 240:
        print(f"error: review is {len(text)} characters, over the 240 cap",
              file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("error: review must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
