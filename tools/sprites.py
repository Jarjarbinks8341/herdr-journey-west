"""Full-body walkers for scenes.py and 16×16 space emblems."""
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SIZE = 24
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

# Weapons point up, 7 wide; the shaft is column 3.
def pole(head, length, shaft="T", foot="T"):
    return head + [f"..o{shaft}o.."] * (length - len(head) - 1) + [f"..o{foot}o.."]

WEAPONS = {
    "tangseng": pole(["..ooo..", ".oyyyo.", "oy.y.yo", "oyyyyyo", "oy.y.yo", ".oyyyo.", "..oyo.."], 20),
    "wukong": pole(["..ooo..", "..oyo..", "..oyo..", "..oyo.."], 20, "R", "y"),
    "bajie": pole(["wwwwwww", "oMoMoMo", "oMMMMMo", ".ooMoo."], 19),
    "wujing": pole(["ow...wo", "ow...wo", "owwowwo", ".owwwo.", "..owo.."], 20),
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
    "bailongma": {"w": "#f6f4ee", "S": "#cfd3da", "B": "#5fa8c8", "y": "#f0b92e", "R": "#c8372c", "N": "#8a8f98"},
}

GRIDS = {"tangseng": TANGSENG, "wukong": WUKONG, "bajie": BAJIE, "wujing": WUJING}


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


def body(name):
    rows = GRIDS[name]
    # Shoes are not eyes: a red-eyed demon still wears black ones.
    rows = rows[:19] + [r.replace("k", "o") for r in rows[19:]]
    if name == "wujing":  # the necklace of nine skulls
        for x, y in ((8, 13), (15, 13), (8, 14), (15, 14), (9, 15), (14, 15), (10, 16), (13, 16), (11, 16), (12, 16)):
            rows = stamp(rows, x, y, ["w"])
    return rows


def frames(name):
    """The road scenes use only the standing frame."""
    pal = {**SKIN, **PALS[name]}
    if name == "bailongma":
        return pal, {"": HORSE + LEGS}
    # Give weapon pixels their own palette so robe colors cannot affect them.
    glyph = {c: chr(0x4E00 + i) for i, c in enumerate(WEAPON_PAL)}
    arm = ["".join(glyph.get(c, c) for c in line) for line in WEAPONS[name]]
    pal.update({glyph[c]: v for c, v in WEAPON_PAL.items()})
    hand = "e" if name == "bajie" else "s"
    rest = stamp(under(shift(arm, 17, 3), body(name)), 19, 17, [hand])
    return pal, {"": rest}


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


def main():
    out = os.path.join(ROOT, "mods", "west-realms", "emblems")
    os.makedirs(out, exist_ok=True)
    for name, (rows, pal) in EMBLEMS.items():
        pal = {"o": O, **pal}
        check(name, rows, pal, 16)
        with open(os.path.join(out, f"{name}.svg"), "w") as target:
            target.write(svg(rows, pal, 16, 20))


if __name__ == "__main__":
    main()
