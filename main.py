import os

PARTS = [
    "The 400-line config is load-bearing: ",
    "remove one line and Hello World ",
    "achieves sentience, files for overtime, ",
    "and starts answering support tickets.",
]

text = "".join(PARTS)
try:
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
except OSError:
    out = "entry.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(text)
