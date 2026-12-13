import os

LINE = "Late because I found my dad's dentures in the rice cooker at 6:40 and had to serve him porridge through a straw."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)
