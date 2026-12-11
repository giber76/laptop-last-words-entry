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

MAX_LINE_CHARS = 120

LINE = "I die at 1% — still richer than your bank balance."

assert 1 <= len(LINE) <= MAX_LINE_CHARS, len(LINE)

def output_dir() -> str:
    """Resolve the output directory, honouring local test overrides."""
    return os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


out_dir = output_dir()
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
