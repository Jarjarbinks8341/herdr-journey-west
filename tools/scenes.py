"""The scenes behind the terminals: the pilgrims on the road, past the Flaming Mountains by night
and through the Dunhuang dunes by day. Pixel art on a 300x175 grid, scaled 8x (needs Pillow).

Text sits on top of this, so everything stays quiet, and the walkers keep to the lower right:
away from most text, and inside the middle 70% that a very wide window still shows. So does everything worth seeing in the sky."""
import math, os, random
from PIL import Image
import sprites

W, H, SCALE = 300, 175, 8
OUT = os.path.join(sprites.ROOT, "backgrounds", "journey-west")
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
WALKERS = [("wujing", 150), ("bajie", 178), ("rider", 208), ("wukong", 242)]


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def mix(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def ridge(base, waves):
    """A skyline: the y of its top at each x."""
    return [base - sum(h * math.sin(x / w + p) for h, w, p in waves) for x in range(W)]


def peaks(base, tops, slope, seed):
    """A skyline of rough triangular mountains, tops being (x, height)."""
    rnd, rough = random.Random(seed), []
    step = 0
    for x in range(W):
        if x % 3 == 0:
            step = rnd.choice((-1, 0, 0, 1))
        rough.append(step)
    return [base - max(0, max(h - abs(x - c) * slope for c, h in tops)) + rough[x] for x in range(W)]


class Canvas:
    def __init__(self):
        self.img = Image.new("RGB", (W, H))
        self.px = self.img.load()

    def dot(self, x, y, c):
        if 0 <= x < W and 0 <= y < H:
            self.px[int(x), int(y)] = c

    def sky(self, stops, bottom):
        """A dithered gradient through the stops, so it reads as pixel art and never bands."""
        colors = [rgb(c) for c in stops]
        for y in range(H):
            v = min(y / bottom, 1) * (len(colors) - 1)
            for x in range(W):
                i = int(v)
                up = (v - i) * 16 > BAYER[y % 4][x % 4] + 0.5
                self.px[x, y] = colors[min(i + up, len(colors) - 1)]

    def disc(self, cx, cy, r, color):
        for y in range(-r, r + 1):
            for x in range(-r, r + 1):
                if x * x + y * y <= r * r + r * 0.6:
                    self.dot(cx + x, cy + y, color)

    def land(self, top, color, lit=None, depth=0):
        """Fills below a skyline. `lit` shades the first `depth` rows on slopes facing the light."""
        for x in range(W):
            y0 = round(top[x])
            facing = top[min(x + 2, W - 1)] > top[max(x - 2, 0)]
            for y in range(max(y0, 0), H):
                near = lit and facing and (y - y0) < depth and (depth - (y - y0)) * 16 / depth > BAYER[y % 4][x % 4]
                self.px[x, y] = lit if near else color

    def cloud(self, x, y, color, size=1):
        for dx, dy, n in ((0, 0, 26), (4, -2, 14), (8, -4, 6), (-6, 2, 20), (12, 2, 22)):
            for i in range(int(n * size)):
                for k in range(2):
                    self.dot(x + dx * size + i, y + dy + k, color)

    def sprite(self, rows, pal, x, y, shade, amount):
        for dy, row in enumerate(rows):
            for dx, c in enumerate(row):
                if c != ".":
                    self.dot(x + dx, y + dy, mix(rgb(pal[c]), shade, amount))

    def walkers(self, ground, shade, amount, shadow):
        for name, x in WALKERS:
            who = "bailongma" if name == "rider" else name
            pal, poses = sprites.frames(who)
            rows = poses[""]
            feet = max(i for i, r in enumerate(rows) if r.strip("."))
            y = round(ground[x + 12]) - feet
            for dx in range(3, 22):
                self.dot(x + dx, y + feet + 1, shadow)
            self.sprite(rows, pal, x, y, shade, amount)
            if name == "rider":
                pal, poses = sprites.frames("tangseng")
                # Without the staff, cut at the waist: he sits behind the horse's neck.
                self.sprite([r[:17] for r in poses[""][:17]], pal, x - 3, y - 6, shade, amount)


def that_is_no_moon(c, cx, cy, r):
    """An easter egg where the moon should be: a battle station, lit from the upper left."""
    rnd = random.Random(1977)
    tones = [rgb(h) for h in ("#2a2c38", "#454855", "#62656f", "#7f828a", "#9a9c9f")]
    dish = (cx - 5, cy - 6, 4.6)
    for y in range(-r, r + 1):
        for x in range(-r, r + 1):
            if x * x + y * y > r * r + r * 0.6:
                continue
            z = math.sqrt(max(0, 1 - (x * x + y * y) / (r * r + r)))
            v = max(0, min(1, (-x * 0.55 - y * 0.5) / r + z * 0.62 + 0.12)) * (len(tones) - 1)
            i = int(v)
            i = min(len(tones) - 1, i + ((v - i) * 16 > BAYER[y % 4][x % 4] + 0.5))
            if y % 5 == 3 or (x + (y // 5) * 4) % 9 == 0:  # hull plates
                i = max(0, i - 1)
            color = tones[i]
            if y in (1, 2):  # the trench
                color = rgb("#1b1c27") if y == 1 else tones[max(0, i - 2)]
            elif i < 2 and rnd.random() < 0.09:  # lit windows on the dark side
                color = rgb("#b0a070")
            d = math.hypot(cx + x - dish[0], cy + y - dish[1])
            if d <= dish[2]:  # the dish: shadow on the near rim, light on the far one
                color = tones[1] if (x + 5) + (y + 6) < -1 else tones[2] if (x + 5) + (y + 6) < 3 else tones[4]
                if d < 1:
                    color = tones[0]
            elif d <= dish[2] + 0.9:
                color = tones[1]
            c.dot(cx + x, cy + y, color)


def night():
    c, rnd = Canvas(), random.Random(7)
    c.sky(["#0c0d17", "#10111f", "#17162b", "#251a35", "#3d1f38", "#5e2932", "#83382c"], 112)
    for _ in range(90):
        x, y = rnd.randrange(W), rnd.randrange(70)
        c.dot(x, y, rgb(rnd.choice(["#4a4a68", "#62628a", "#8a88a8"])))
    that_is_no_moon(c, 227, 50, 15)
    for x, y, s in ((190, 56, 1), (240, 58, 1), (60, 30, 1.3)):
        c.cloud(x, y, rgb("#241d36"), s)
    far = peaks(112, [(20, 26), (64, 40), (112, 30), (158, 48), (206, 34), (252, 52), (296, 36)], 1.15, 3)
    for x in range(W):  # the peaks burn
        tall = max(0, 2.6 + 2.4 * math.sin(x / 2.3) + 2.2 * math.sin(x / 5.1 + 1) + rnd.random() * 2)
        for i in range(int(tall)):
            c.dot(x, far[x] - 1 - i, rgb("#d8923a" if i < tall * 0.35 else "#c05626" if i < tall * 0.7 else "#8a2f2c"))
    c.land(far, rgb("#2b1524"), rgb("#6a2a28"), 12)
    for cx, top in ((64, 72), (158, 64), (252, 60)):  # lava runs down the tallest
        x = cx
        for y in range(top + 2, 112):
            x += rnd.choice((-1, 0, 0, 1))
            c.dot(x, y, rgb("#c05626"))
            c.dot(x + 1, y, rgb("#8a2f2c"))
    c.land(peaks(118, [(0, 16), (44, 10), (96, 20), (140, 9), (190, 15), (236, 8), (284, 18)], 0.7, 5), rgb("#1c1020"), rgb("#33182a"), 6)
    road = ridge(128, [(2.5, 38, 0.4), (1.2, 15, 2)])
    c.land(road, rgb("#17101e"))
    for x in range(W):
        for y in range(round(road[x]), round(road[x]) + 7):
            if (y - road[x]) * 2.2 < BAYER[y % 4][x % 4]:
                c.dot(x, y, rgb("#33202c"))
    for _ in range(150):
        c.dot(rnd.randrange(W), rnd.randrange(140, H), rgb(rnd.choice(["#231826", "#2a1c2a", "#0f0b16"])))
    for _ in range(46):  # embers on the wind
        c.dot(rnd.randrange(W), rnd.randrange(48, 122), rgb(rnd.choice(["#c05626", "#8a2f2c", "#d8923a"])))
    c.walkers([y + 3 for y in road], rgb("#1a1024"), 0.22, rgb("#0f0b16"))
    return c.img


def pagoda(c, x, y, wall, roof):
    for level in range(5):
        half, top = 7 - level, y - level * 6
        for dy in range(4):
            for dx in range(-half + 2, half - 1):
                c.dot(x + dx, top - dy, wall)
        for dx in range(-half - 1, half + 2):
            c.dot(x + dx, top - 4, roof)
        for dx in range(-half + 1, half):
            c.dot(x + dx, top - 5, roof)
    for dy in range(5):
        c.dot(x, y - 30 - dy, roof)


def day():
    c, rnd = Canvas(), random.Random(11)
    c.sky(["#f7eeda", "#f8ebd2", "#f8e4c4", "#f7dab4", "#f3cda4"], 104)
    c.disc(226, 50, 12, rgb("#eba78a"))
    for x, y, s in ((188, 62, 1.1), (236, 45, 1), (40, 30, 1.4), (120, 46, 1)):
        c.cloud(x, y, rgb("#fffaf0"), s)
    for i in range(5):  # geese, going the same way
        for side in (-1, 1):
            x, y = 174 - i * 5, 44 + side * i * 2
            for dx, dy in ((-1, -1), (0, 0), (1, -1)):
                c.dot(x + dx, y + dy, rgb("#a08468"))
    c.land(peaks(106, [(18, 30), (58, 44), (104, 28), (170, 36), (214, 22), (268, 46)], 0.95, 4), rgb("#c3d6c8"), rgb("#d6e2d2"), 16)
    c.land(peaks(110, [(0, 22), (40, 18), (88, 30), (136, 16), (190, 14), (240, 26), (298, 24)], 0.8, 9), rgb("#a9c8ba"), rgb("#bdd5c6"), 10)
    pagoda(c, 88, 84, rgb("#e8c89c"), rgb("#b8694e"))
    c.land(ridge(112, [(6, 34, 0.5), (2, 13, 1)]), rgb("#e6bd88"), rgb("#f2d3a2"), 9)
    c.land(ridge(119, [(5, 27, 2.6), (1.5, 11, 0)]), rgb("#deb07a"), rgb("#ecc896"), 9)
    road = ridge(128, [(2.5, 38, 0.4), (1.2, 15, 2)])
    c.land(road, rgb("#ecca98"))
    for x in range(W):
        for y in range(round(road[x]), round(road[x]) + 7):
            if (y - road[x]) * 2.2 < BAYER[y % 4][x % 4]:
                c.dot(x, y, rgb("#f6dfb6"))
    for k in range(5):  # wind ripples
        for x in range(W):
            if (x + k * 17) % 46 < 30:
                c.dot(x, 144 + k * 7 + 1.6 * math.sin(x / 9 + k), rgb("#e0b880"))
    c.walkers([y + 3 for y in road], rgb("#f3dcb4"), 0.10, rgb("#cfa06c"))
    return c.img


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, draw in (("dark", night), ("light", day)):
        path = os.path.join(OUT, f"scene-{name}.png")
        draw().resize((W * SCALE, H * SCALE), Image.NEAREST).save(path, optimize=True)
        print("wrote", os.path.normpath(path))
