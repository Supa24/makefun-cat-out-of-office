import os

line = (
    "AUTO-REPLY: She returns Monday. One emergency is recognized: "
    "my empty bowl. Contact the neighbor with the spare key. "
    "You can see the bottom in one corner, so legally it is. — the cat"
)

assert 1 <= len(line) <= 200 and "\n" not in line
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
