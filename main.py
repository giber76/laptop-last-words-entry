"""The Funniest One-Line Thing Your Laptop Said Before Dying — entry program.

Writes a single original line (50 characters, within the 1-120 gate)
to /output/entry.txt. Nothing else is written.

Joke construction: the laptop states its own death plainly at 1%, then
the punchline turns the battery percentage into a bank-balance insult —
the dying machine is still richer than its owner. The parallel lands on
first read, the voice is sarcastic and resigned, and it avoids the
saturated charger / tabs / browser-history angles.
"""
import os

LINE = "I die at 1% — still richer than your bank balance."

assert 1 <= len(LINE) <= 120, len(LINE)

out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
