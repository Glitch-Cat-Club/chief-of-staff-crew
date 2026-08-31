"""Shrink an image in place, keeping it visually the same.

    uv run --no-project --with pillow python tools/shrink_image.py site/hero.jpg 1600
"""
import os
import sys

from PIL import Image

path = sys.argv[1]
longest = int(sys.argv[2]) if len(sys.argv) > 2 else 1600
before = os.path.getsize(path)
im = Image.open(path)
w, h = im.size
im.thumbnail((longest, longest))
im.convert("RGB").save(path, quality=82, optimize=True)
after = os.path.getsize(path)
print(f"{path}: {w}x{h} {before/1048576:.1f} MiB -> {im.size[0]}x{im.size[1]} {after/1024:.0f} KiB")
