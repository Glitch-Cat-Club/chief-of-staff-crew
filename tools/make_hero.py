"""Create the deliberately oversized header photo the auditor is meant to catch.

    uv run --no-project --with pillow python tools/make_hero.py
"""
import os
import random

from PIL import Image

out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site", "hero.jpg")
w, h = 4800, 3200
im = Image.new("RGB", (w, h))
px = im.load()
random.seed(7)
for y in range(0, h, 4):
    for x in range(0, w, 4):
        c = (random.randint(30, 90), random.randint(20, 60), random.randint(40, 110))
        for dy in range(4):
            for dx in range(4):
                if y + dy < h and x + dx < w:
                    px[x + dx, y + dy] = c
im.save(out, quality=98, subsampling=0)
print(f"{out}: {os.path.getsize(out) / 1048576:.1f} MiB")
