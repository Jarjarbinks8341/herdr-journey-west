"""Draws the Journey to the West cast and the space emblems: SVGs for the app, PNGs for system banners.

Characters are 24x24 grids written as three 8-column chunks, emblems 16x16. "." is empty.
    python3 tools/sprites.py            # writes into mods/
    python3 tools/sprites.py sheet.png  # also a contact sheet to look at
"""
import math, os, sys
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SIZE = 24
DISPLAY = 36  # must match SPRITE_SIZE in pilgrims/main.js, or Herdr resamples the pixels
O = "#2a1e18"
SKIN = {"o": O, "s": "#f4cfa6", "S": "#dba67c", "k": "#1b1b1b", "m": "#b4574a", "z": "#7a4a30"}

FEET = [".......okko..okko.......", ".......oooo..oooo......."]
CHEST = [
    ".....oCCCcyyyycCCCo.....",
    "....oCCCCCcyycCCCCCo....",
    "....oCcCCCCccCCCCcCo....",
    "....oCcCCCCccCCCCcCo....",
    "....oCcCbbbbbbbbCcCo....",
]
ROBE = CHEST + [
    "....ossCCCCccCCCCsso....",
    ".....ooCCCCccCCCCoo.....",
    "......oCCCCccCCCCo......",
    "......oCcCCccCCcCo......",
] + FEET
TUNIC = CHEST + [
    "....ossoCCCccCCCosso....",
    ".....oo.oCCccCCo.oo.....",
    "........oPPooPPo........",
    "........oPPooPPo........",
] + FEET
WIDE = [
    "....oCCCCCeeeeCCCCCo....",
    "...oCCCCCeeeeeeCCCCCo...",
    "...oCcCCeeeeeeeeCCcCo...",
    "...oCcCCeeeEEeeeCCcCo...",
    "...oCcCCeeeeeeeeCCcCo...",
    "...oeeoCbbbbbbbbCoeeo...",
    "....oooCCCCccCCCCooo....",
    "......oPPPPooPPPPo......",
    "......oPPPPooPPPPo......",
    ".....okkkko..okkkko.....",
    ".....oooooo..oooooo.....",
]
N = "." * 24

TANGSENG = [
    "...........oo...........",
    "........o.oyyo.o........",
    ".......oyooyyooyo.......",
    ".......oyRyRRyRyo.......",
    "......oyRRyyyyRRyo......",
    "......oRRyRRRRyRRo......",
    "......oyyyyyyyyyyo......",
    "......oRssssssssRo......",
    "......oRskssssksRo......",
    "......oRskssssksRo......",
    "......oRssssssssRo......",
    "......oRsssmmsssRo......",
    "......oRosssssso" "Ro......",
] + ROBE
WUKONG = [
    "...rr..............rr...",
    "..r..rr..........rr..r..",
    ".......rr.oyyo.rr.......",
    "........ooyyyyoo........",
    ".......ohhhhhhhho.......",
    "......ohyyyyyyyyho......",
    "......ohhsshhsshho......",
    ".....oohsssssssshoo.....",
    "....osohskssssks" "hoso....",
    "....osohskssssks" "hoso....",
    ".....oohssSSSSss" "hoo.....",
    "......ohhsmmmmsh" "ho......",
    ".......ohhsssshho.......",
] + TUNIC
BAJIE = [
    N, N,
    "........oooooooo........",
    ".......oKKKKKKKKo.......",
    "......oKKKKyyKKKKo......",
    "....oooKKKKKKKKKKooo....",
    "...oeeoeeeeeeeeeeoeeo...",
    "...oEeeeeeeeeeeeeeeEo...",
    "...oEEoeekeeeekeeoEEo...",
    "....oEoeekeeeekeeoEo....",
    ".....ooeeNNNNNNeeoo.....",
    "......oeeNxNNxNeeo......",
    ".......oeNNNNNNeo.......",
] + WIDE
WUJING = [
    N, N,
    "........oooooooo........",
    ".......osssssssso.......",
    "......osssssssssso......",
    "......oyyyyyyyyyyo......",
    ".....oHossssssssoHo.....",
    "....oHHosHHssHHsoHHo....",
    "....oHHoskssssksoHHo....",
    "....oHHoskssssksoHHo....",
    "....oHHHssSSSSssHHHo....",
    ".....oHHHHmmmmHHHHo.....",
    "......oHHHHHHHHHHo......",
] + ROBE
NEZHA = [
    N,
    ".....ooo........ooo.....",
    "....ohhho......ohhho....",
    "....ohhhoooooooohhho....",
    "....orrrhhhhhhhhrrro....",
    ".....oohhhhhhhhhhoo.....",
    "......ohhhshhshhho......",
    "......ohsssrrsssho......",
    "......ossksssskss" "o......",
    "......ossksssskss" "o......",
    "......osBssssssBso......",
    "......ossssmmsssso......",
    ".......oosssssso" "o.......",
] + CHEST + [
    "....ossoCCCccCCCosso....",
    ".....oo.oPPooPPo.oo.....",
    "........oPPooPPo........",
    ".....oFFFo....oFFFo.....",
    ".....FyYyF....FyYyF.....",
    ".....oFFFo....oFFFo.....",
]
ERLANG = [
    N,
    "...........oo...........",
    ".........ooyyoo.........",
    ".......oyWyWWyWyo.......",
    "......ohyyyyyyyyho......",
    "......ohhhhhhhhhho......",
    "......ohhssYYsshho......",
    "......ohsssEEsssho......",
    ".....oShskssssks" "hSo.....",
    ".....oShskssssks" "hSo.....",
    "......ohssssssss" "ho......",
    "......ohsssmmsss" "ho......",
    "......ohossssssoho......",
] + TUNIC
NIUMOWANG = [
    "..oo................oo..",
    ".oIo................oIo.",
    ".oIIo...oooooooo...oIIo.",
    "..oIIoooeeeeeeeeoooIIo..",
    "...oIIIoeeeeeeeeoIIIo...",
    "....oooeeeeeeeeeeooo....",
    "....oEoeeeeeeeeeeoEo....",
    ".....ooeEEeeeeEEeoo.....",
    "......oeekeeeekeeo......",
    "......oeekeeeekeeo......",
    ".......oNNNNNNNNo.......",
    ".......oNxNNNNxNo.......",
    "........oNyyyyNo........",
] + WIDE
HORSE = [
    N,
    "..................y..y..",
    "..................yoyo..",
    "..............ooooooo...",
    ".............oBBwwwwwo..",
    "............oBBwwwkwwwo.",
    "............oBBwwwkwwwwo",
    "...........oBBwwwwwwwSNo",
    "...........oBBwwwwwwwwwo",
    "..oo......oBBwwwwoooooo.",
    ".oBBo.....oBBwwwwo......",
    "oBBBBoooooooBwwwwo......",
    "oBBBowwwwRRRRwwwwo......",
    "oBBowwwwwRyyRwwwwwo.....",
    "oBBowwwwwRRRRwwwwwo.....",
    "oBBowwwwwwyywwwwwwo.....",
    "oBooSwwwwwwwwwwwwwo.....",
    ".oB.oSwwwSSSSSwwwo......",
]
LEGS = ["....owwowwo..owwowwo...."] * 4 + ["....okkokko..okkokko....", "....ooooooo..ooooooo...."]
LEGS_RUN = ["...owwo.owwo.owwo.owwo.."] * 2 + ["..owwo...owwowwo...owwo."] * 2 + [
    "..okko...okkokko...okko.", "..oooo...oooooooo..oooo."]

# Weapons point up, 7 wide; the shaft is column 3.
def pole(head, length, shaft="T", foot="T"):
    return head + [f"..o{shaft}o.."] * (length - len(head) - 1) + [f"..o{foot}o.."]

WEAPONS = {
    "tangseng": pole(["..ooo..", ".oyyyo.", "oy.y.yo", "oyyyyyo", "oy.y.yo", ".oyyyo.", "..oyo.."], 20),
    "wukong": pole(["..ooo..", "..oyo..", "..oyo..", "..oyo.."], 20, "R", "y"),
    "bajie": pole(["wwwwwww", "oMoMoMo", "oMMMMMo", ".ooMoo."], 19),
    "wujing": pole(["ow...wo", "ow...wo", "owwowwo", ".owwwo.", "..owo.."], 20),
    "nezha": pole(["...w...", "..owo..", ".owwwo.", "..owo..", ".rryrr.", ".r.T.r."], 20),
    "erlang": pole(["...w...", "w.owo.w", "wowwwow", "owwwwwo", ".oywyo."], 20),
    "niumowang": pole(["..ooo..", ".oMMMo.", ".oMwMo.", ".oMMMo."], 20, "M", "M"),
}
WEAPON_PAL = {"T": "#8a5a30", "w": "#dfe6ee", "M": "#8c93a0", "y": "#f0b92e", "R": "#c8322a", "r": "#d8342c", "o": O}

PALS = {
    "tangseng": {"C": "#c8372c", "c": "#f0b92e", "y": "#f0b92e", "b": "#f0b92e", "R": "#c8372c", "k": "#1b1b1b"},
    "wukong": {"C": "#eab02c", "c": "#b67c18", "y": "#ffd84a", "b": "#c8322a", "h": "#8a4f24", "r": "#d8342c",
               "P": "#d9772a", "m": "#b4574a"},
    "bajie": {"C": "#3b4660", "c": "#2a3348", "b": "#c8322a", "e": "#f3b3a6", "E": "#d98a80", "K": "#3a3440", "y": "#f0b92e",
              "N": "#e58e86", "x": "#8e4640", "P": "#5a6480"},
    "wujing": {"C": "#2f6a78", "c": "#1f4a56", "y": "#f0b92e", "b": "#8a5a30", "H": "#9c3a22", "s": "#d9b18a", "S": "#b88a64",
               "w": "#f3ead6"},
    "nezha": {"C": "#e4503c", "c": "#ffd2b8", "y": "#f0b92e", "b": "#f0b92e", "h": "#26202c", "r": "#d8342c", "B": "#f0a08c",
              "P": "#4f9a6a", "F": "#f07a22", "Y": "#c8322a"},
    "erlang": {"C": "#c9d2de", "c": "#8794a8", "y": "#f0b92e", "b": "#3a62a8", "h": "#26202c", "W": "#e8eef6", "Y": "#fff0a0",
               "E": "#3a62a8", "P": "#3a62a8"},
    "niumowang": {"C": "#3a2a34", "c": "#c8322a", "b": "#f0b92e", "e": "#7a4a3a", "E": "#543028", "I": "#efe3c4", "y": "#f0b92e",
                  "N": "#c79a86", "x": "#3a2020", "k": "#ff5a2a", "P": "#2a2028", "z": "#2a1812"},
    "bailongma": {"w": "#f6f4ee", "S": "#cfd3da", "B": "#5fa8c8", "y": "#f0b92e", "R": "#c8372c", "N": "#8a8f98"},
}
GRIDS = {"tangseng": TANGSENG, "wukong": WUKONG, "bajie": BAJIE, "wujing": WUJING, "nezha": NEZHA, "erlang": ERLANG,
         "niumowang": NIUMOWANG, "bailongma": HORSE + LEGS}
CAST = list(GRIDS)

# The editions: enlightened, in gold with a halo. The Six-Eared Macaque looks like Wukong, almost.
GOLD = {
    "tangseng": {"C": "#f0c040", "c": "#fff0b0", "R": "#e8a820"},
    "wukong": {"C": "#fff0c0", "c": "#e0a828", "h": "#c98a2c", "P": "#c8322a"},
    "bajie": {"C": "#e8a820", "c": "#b67c18", "K": "#c8322a", "P": "#c8322a"},
    "wujing": {"C": "#e8a820", "c": "#b67c18", "H": "#5a3a8a"},
    "bailongma": {"w": "#fff2c0", "S": "#e6c468", "B": "#e8842a"},
    "nezha": {"C": "#f7a8c0", "c": "#fff0f4", "P": "#e0608a", "h": "#4a2a5a"},
    "erlang": {"C": "#f0c040", "c": "#b67c18", "b": "#7a3aa8", "P": "#7a3aa8"},
    "niumowang": {"C": "#8a1f1a", "c": "#f0b92e", "e": "#4a4a5a", "E": "#30303c", "N": "#9a9aa8"},
}
MACAQUE = {"C": "#5a4a7a", "c": "#3a2e54", "h": "#3e3a48", "r": "#7a5ac0", "s": "#d8c0b0", "k": "#b02020", "P": "#4a4458"}

BADGE = {
    "blocked": (["..oo..", ".o!!o.", ".o!!o.", ".o!!o.", "..oo..", ".o!!o.", "..oo.."], {"!": "#ff4a26"}),
    # A scroll of scripture.
    "done": (["oooooo", "o@oo@o", "o####o", "o#==#o", "o####o", "o#==#o", "o@oo@o", "oooooo"],
             {"@": "#c8322a", "#": "#fff2cc", "=": "#8a6a3a"}),
}


def stamp(rows, x0, y0, art):
    """Draws art at x0,y0; "." keeps what is there, and anything off the grid is dropped."""
    out = [list(r) for r in rows]
    for dy, line in enumerate(art):
        for dx, c in enumerate(line):
            if c != "." and 0 <= y0 + dy < SIZE and 0 <= x0 + dx < SIZE:
                out[y0 + dy][x0 + dx] = c
    return ["".join(r) for r in out]


def under(back, front):
    return ["".join(f if f != "." else b for b, f in zip(x, y)) for x, y in zip(back, front)]


def shift(rows, dx=0, dy=0):
    return stamp([N] * SIZE, dx, dy, rows)


def flat(art):
    """The weapon lying down, point to the right."""
    return ["".join(row[x] for row in reversed(art)) for x in range(len(art[0]))]


def body(name):
    rows = GRIDS[name]
    # Shoes are not eyes: a red-eyed demon still wears black ones.
    rows = rows[:19] + [r.replace("k", "o") for r in rows[19:]]
    if name == "wujing":  # the necklace of nine skulls
        for x, y in ((8, 13), (15, 13), (8, 14), (15, 14), (9, 15), (14, 15), (10, 16), (13, 16), (11, 16), (12, 16)):
            rows = stamp(rows, x, y, ["w"])
    if name == "nezha":  # the red sash that floats around him
        rows = under(stamp([N] * SIZE, 0, 9, ["..rr....................", ".r..r..............rr...", ".r...r............r..r..",
                                               "..r...............r...r.", "...rr................r..", ".....r..............r..."]), rows)
    return rows


def asleep(rows):
    ys = [y for y, r in enumerate(rows[:12]) if "k" in r]
    out = list(rows)
    for y in ys:
        out[y] = out[y].replace("k", "z" if y == ys[-1] else "?")
    return out


def frames(name):
    """Every pose with its palette; "?" is an eyelid, in the color of the face."""
    pal = {**SKIN, **PALS[name], "Z": "#9aa8c8", "*": "#ffd84a", "+": "#fff4c0", "d": "#c8b48a"}
    pal["?"] = pal["e"] if name in ("bajie", "niumowang") else pal["w"] if name == "bailongma" else pal["s"]
    if name == "bailongma":
        rest, run = HORSE + LEGS, HORSE + LEGS_RUN
        up, hit = rest, shift(run, 0, -1)
        hit = stamp(hit, 0, 20, ["d..", ".d.", "d.d"])
    else:
        # Weapon colors are upper-cased apart from the body's, so a robe never recolors a spear.
        glyph = {c: chr(0x4E00 + i) for i, c in enumerate(WEAPON_PAL)}
        arm = ["".join(glyph.get(c, c) for c in line) for line in WEAPONS[name]]
        pal.update({glyph[c]: v for c, v in WEAPON_PAL.items()})
        me = body(name)
        hand = "e" if name in ("bajie", "niumowang") else "s"
        rest = stamp(under(shift(arm, 17, 3), me), 19, 17, [hand])
        up = stamp(under(shift(arm, 16, 0), shift(me, -1, 0)), 18, 11, ["ooo", "o" + hand + "o", "ooo"])
        hit = stamp(shift(me, -1, 0), 24 - len(arm), 12, flat(arm))
        hit = stamp(hit, 13, 14, ["ooo", "o" + hand + "o", "ooo"])
        hit = stamp(hit, 20, 8, ["*..*", ".++.", "*..*"])
    nap = asleep(rest)
    z1, z2 = ["ZZZ", ".Z.", "ZZZ"], ["ZZZZ", "..Z.", ".Z..", "ZZZZ"]
    low, high = (1, 4), (0, 0)
    out = {"": rest, "-work": up, "-2": hit, "-idle": stamp(nap, *low, z1), "-idle-2": stamp(nap, *high, z2)}
    for state, (art, colors) in BADGE.items():
        out[f"-{state}"] = stamp(rest, 0, 0, art)
        pal.update(colors)
    return pal, out


def halo(rows, cx=11.5, cy=8, r=9.6):
    ring = [["."] * SIZE for _ in range(SIZE)]
    for y in range(SIZE):
        for x in range(SIZE):
            if abs(math.hypot(x - cx, y - cy) - r) < 0.55:
                ring[y][x] = "&"
    return under(["".join(r) for r in ring], rows)


def everything():
    for name in CAST:
        pal, poses = frames(name)
        for pose, rows in poses.items():
            yield name + pose, rows, pal
        center = {"cx": 17, "cy": 6.5, "r": 6.3} if name == "bailongma" else {}
        for pose, rows in poses.items():
            yield f"{name}-rare{pose}", halo(rows, **center), {**pal, **GOLD[name], "&": "#f7c948"}
    pal, poses = frames("wukong")
    for pose, rows in poses.items():
        yield f"wukong-macaque{pose}", rows, {**pal, **MACAQUE, "?": MACAQUE["s"]}


EMBLEMS = {
    "huaguoshan": (["................", ".........oo.....", "........oGGo....", ".......oGGo.....", "...ooo.oGoooo...", "..oPPPooooPPPo..",
                    ".oPPPPPooPPPPPo.", ".oPpPPPPPPPPPPo.", ".oPpPPPPrPPPPPo.", ".oPPPPPPrPPPPPo.", "..oPPPPPrPPPPo..", "..oPPPPPPrPPPo..",
                    "...oPPPPPPPPo...", "....ooPPPPoo....", "......oooo......", "................"],
                   {"P": "#f29a8c", "p": "#ffd0c0", "r": "#d86a60", "G": "#5f9a4a"}),
    "tiangong": (["................", ".......oo.......", "......oyyo......", "...oooyyyyooo...", "..oRRRRRRRRRRo..", ".oRRRRRRRRRRRRo.",
                  "..oyyyyyyyyyyo..", "...oRo.oo.oRo...", "...oRooKKooRo...", "...oRooKKooRo...", "...oRooKKooRo...", "..owwwwwwwwwwo..",
                  ".owwwwwwwwwwwwo.", ".owwwoowwwoowwo.", "..ooo..ooo..oo..", "................"],
                 {"R": "#c8372c", "y": "#f0b92e", "K": "#5a2018", "w": "#e8f0f8"}),
    "longgong": (["................", ".......oo.......", "..oo...oyo..oo..", "..oyo..oyo.oyo..", "..oyo..oyo.oyo..", "..oyyooyyooyyo..",
                  "...oyyyyyyyyo...", "....oooyyooo....", "......oyyo......", "......oyyo......", ".oo...oyyo...oo.", "oBBo.ooyyoo.oBBo",
                  "oBBBoBBBBBBoBBBo", "obBBBBbBBbBBBBbo", ".obbbbobbobbbbo.", "..oooo.oo.oooo.."],
                 {"y": "#f0b92e", "B": "#4fa0c8", "b": "#2f6a98"}),
    "wuxingshan": (["................", "......oo........", ".....oGGo.......", ".....oGGo.oo....", "..oo.oGgooGGo...", ".oGGooGgooGGo.o.",
                    ".oGGooGgooGgooGo", ".oGgooGgooGgooGo", ".oGgGGGgGGGgGGGo", ".oGGGGyyyyGGGgGo", ".oGGGGyRRyGGGGGo", ".oGgGGyRRyGGGGo.",
                    "..oGGGyyyyGGGo..", "..oGGGGGGGGGGo..", "...oooooooooo...", "................"],
                   {"G": "#8c93a0", "g": "#646b78", "y": "#f0d070", "R": "#c8322a"}),
    "huoyanshan": (["................", ".......oo.......", "......oFo..o....", ".....oFFo.oFo...", "..o..oFFFooFo...", ".oFo.oFFFFFFo...",
                    ".oFFooFFYFFFFo..", ".oFFFFFYYFFFFFo.", ".oFFFFYYYYFFFFo.", ".oFFYYYYwYYFFFo.", ".oFFYYwwwYYYFFo.", "..oFYYwwwwYYFo..",
                    "..oFFYwwwwYFFo..", "...oFFYYYYFFo...", "....oooooooo....", "................"],
                   {"F": "#e0461c", "Y": "#f7a02a", "w": "#fff0a0"}),
    "pansidong": (["w......w......w.", ".w.....w.....w..", "..w..wwwww..w...", "...ww..w..ww....", "...w.w.w.w.w....", "..w...www...w...",
                   "..w..oooo...w...", "wwwwoPPPPowwwww.", "..w.oPrrPo..w...", "..w..oooo...w...", "..wo.owwwo.ow...", "...w.w.w.w.w....",
                   "...ww..w..ww....", "..w..wwwww..w...", ".w.....w.....w..", "w......w......w."],
                  {"w": "#b8a8d8", "P": "#5a3a8a", "r": "#ff5a4a"}),
    "lingshan": (["................", ".......oo.......", "......oPPo......", "......oPPo......", "..oo.oPppPo.oo..", ".oPPooPppPooPPo.",
                  ".oPpPoPppPoPpPo.", ".oPppPPppPPppPo.", "..oPppPppPppPo..", "..oPppPyyPppPo..", "...oPppyyppPo...", "....oPPPPPPo....",
                  ".ooooooooooooo..", ".oGGGGGGGGGGGo..", "..ooooooooooo...", "................"],
                 {"P": "#f7a8c0", "p": "#fff0f4", "y": "#f0b92e", "G": "#5f9a6a"}),
}


def check(name, rows, pal, size):
    assert len(rows) == size, f"{name}: {len(rows)} rows"
    for y, r in enumerate(rows):
        assert len(r) == size, f"{name} row {y}: {len(r)} wide"
        for c in r:
            assert c == "." or c in pal, f"{name} row {y}: no color for {c!r}"


def svg(rows, pal, size, display):
    rects = []
    for y, row in enumerate(rows):
        x = 0
        while x < size:
            c, start = row[x], x
            while x < size and row[x] == c:
                x += 1
            if c != ".":
                rects.append(f'<rect x="{start}" y="{y}" width="{x - start}" height="1" fill="{pal[c]}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{display}" height="{display}" viewBox="0 0 {size} {size}" '
            f'shape-rendering="crispEdges">{"".join(rects)}</svg>\n')


def picture(rows, pal, size, scale):
    img = Image.new("RGBA", (size, size))
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            if c != ".":
                h = pal[c]
                img.putpixel((x, y), tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) + (255,))
    return img.resize((size * scale, size * scale), Image.NEAREST)


def main():
    out = {k: os.path.join(ROOT, "mods", *p) for k, p in
           {"sprites": ("pilgrims", "sprites"), "banners": ("pilgrims", "banners"), "emblems": ("west-realms", "emblems")}.items()}
    for path in out.values():
        os.makedirs(path, exist_ok=True)
    pictures = {}
    for name, rows, pal in everything():
        check(name, rows, pal, SIZE)
        open(os.path.join(out["sprites"], f"{name}.svg"), "w").write(svg(rows, pal, SIZE, DISPLAY))
        if name.endswith(("-blocked", "-done")):
            picture(rows, pal, SIZE, 8).save(os.path.join(out["banners"], f"{name}.png"))
        pictures[name] = (rows, pal)
    for name, (rows, pal) in EMBLEMS.items():
        pal = {"o": O, **pal}
        check(name, rows, pal, 16)
        open(os.path.join(out["emblems"], f"{name}.svg"), "w").write(svg(rows, pal, 16, 20))
    print(len(pictures), "sprites,", len(EMBLEMS), "emblems")
    if len(sys.argv) > 1:
        poses = ["", "-work", "-2", "-idle", "-idle-2", "-blocked", "-done", "-rare", "-rare-2"]
        s = 6
        sheet = Image.new("RGB", (len(poses) * 24 * s, (len(CAST) + 1) * 24 * s + 16 * s), "#e6d8b4")
        for j, name in enumerate(CAST + ["wukong-macaque"]):
            for i, pose in enumerate(poses):
                if name + pose in pictures:
                    im = picture(*pictures[name + pose], SIZE, s)
                    sheet.paste(im, (i * 24 * s, j * 24 * s), im)
        for i, (rows, pal) in enumerate(EMBLEMS.values()):
            im = picture(rows, {"o": O, **pal}, 16, s)
            sheet.paste(im, (i * 18 * s, (len(CAST) + 1) * 24 * s), im)
        sheet.save(sys.argv[1])


if __name__ == "__main__":
    main()
