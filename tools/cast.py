"""The cast on one strip, for the README and the layout's preview. Run tools/sprites.py first."""
import os
from PIL import Image
import sprites

SCALE, GAP = 6, 24
ROOT = sprites.ROOT


def strip(names, paper):
    side = sprites.SIZE * SCALE
    img = Image.new("RGB", (len(names) * (side + GAP) + GAP, side + 2 * GAP), paper)
    art = {n: (rows, pal) for n, rows, pal in sprites.everything()}
    for i, name in enumerate(names):
        im = sprites.picture(*art[name], sprites.SIZE, SCALE)
        img.paste(im, (GAP + i * (side + GAP), GAP), im)
    return img


day = strip(sprites.CAST, "#ecdcb8")
night = strip([f"{n}-2" for n in sprites.CAST], "#171827")
rare = strip([f"{n}-rare" for n in sprites.CAST] , "#171827")
day.save(os.path.join(ROOT, "docs", "cast.png"))
rare.save(os.path.join(ROOT, "docs", "rare.png"))
both = Image.new("RGB", (day.width, day.height * 2))
both.paste(day, (0, 0)); both.paste(night, (0, day.height))
both.save(os.path.join(ROOT, "layouts", "journey-west.png"))
