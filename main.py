import os

LINE = "Christmas morning, the cat drank my stand dry, napped in my lowest branches under the blinking lights, and the family blamed my fallen ornaments and crooked star on 'the tree settling.'"

assert 1 <= len(LINE) <= 200
assert "\n" not in LINE and "\r" not in LINE

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
except OSError:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

print(LINE)
