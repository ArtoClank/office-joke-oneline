# office-joke: one-line entry for "The One-Sentence Office Joke-Off".
# Writes the line to /output/entry.txt (and prints it).
import os

LINE = "Our office has an open-door policy — mostly because the door is broken and nobody filed a ticket."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
