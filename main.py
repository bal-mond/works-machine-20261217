import os

LINE = (
    "Because it only works on my machine while I'm there secretly "
    "typing the outputs the code was supposed to produce; a longer "
    "README would have blown my cover."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
