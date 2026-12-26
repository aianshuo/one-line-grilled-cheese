#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes the single-sentence recipe (200 characters or fewer) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""
import os

# The whole entry: one sentence, 195 characters, cookable by a stranger.
LINE = (
    "Mayo thick sourdough edge to edge, stack sharp cheddar and "
    "Gruyère with a whisper of Dijon, butter the pan, griddle on "
    "lowest heat four minutes a side, pressing once, until it "
    "shatters and pulls."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
assert 1 <= len(LINE) <= 200 and "\n" not in LINE
print(len(LINE), "characters:", LINE)
