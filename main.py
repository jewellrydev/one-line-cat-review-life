import os

ENTRY = "Three stars: great lap, terrible hours. He chose the 11 p.m. deploy over my dinner, so I chose his keyboard as my litter box."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
