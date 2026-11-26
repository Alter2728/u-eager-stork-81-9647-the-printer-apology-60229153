"""Draft was a generic out-of-paper apology with no surprise or punch.
Revision uses a specific duplex error reframed as toner sabotage,
giving the printer a guilty, confessional voice in fewer beats."""

import os

TEXT = "Sorry I printed every other page upside down — not duplex, just sabotage with toner."

assert TEXT == TEXT.strip()
assert "\n" not in TEXT and "\r" not in TEXT
assert 1 <= len(TEXT) <= 120

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
