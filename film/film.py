"""The film of the site: the PS1 Link, a PlayStation, a TV, a phone and a lamp.

  blender -b --factory-startup -P film/film.py -- frames 0-380 PNG_DIR [px] [samples]
  blender -b --factory-startup -P film/film.py -- hero PNG_DIR [px] [samples]      (the opening in two layers: base.png and tiles.png)
  blender -b --factory-startup -P film/film.py -- closing PNG_DIR/closing.png
  blender -b --factory-startup -P film/film.py -- camera docs/film.json            (chapters and where each screen is)
  blender -b --factory-startup -P film/film.py -- save FILE.blend

Run the first three with CASE=black and CASE=white, then film/encode.sh. 1 unit = 10 cm next to the console.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *

TRI, CIR, CRS, SQR = (mat(n, c, .35, 0, .6) for n, c in (("tri", "2FD6A2"), ("cir", "FF5A5F"), ("crs", "6FA8FF"), ("sqr", "FF7AD9")))
CASES = os.path.join(HERE, "..", "docs", "case", "multicolour", "pad")
dev, base, lid, board = dongle(CASES, {})
for m, x, y, rows in ((TRI, 0, 48.9, "...#... ..###.. ..#.#.. .##.##. .#...#. ##...## #######"), (CIR, 8.6, 40.3, ".#####. ##...## #.....# #.....# #.....# ##...## .#####."),
                      (CRS, 0, 31.7, "##...## .##.##. ..###.. ..###.. ..###.. .##.##. ##...##"), (SQR, -8.6, 40.3, "####### #.....# #.....# #.....# #.....# #.....# #######")):
    pixels(rows.split(), .8 * MM, .6 * MM, m, lid, (x * MM, y * MM, 11.5 * MM))

# ---------- the console (27 x 18.8 x 6 cm) ----------
GREY, SHADE, DARK, KEYS = mat("grey", "A3A3AB", .6), mat("grey2", "8F8F98", .6), mat("dark", "2A2B31", .6), mat("keys", "96969F", .5)
ps = empty("console")
slab("low", 2.7, 1.88, .22, .05, .02, GREY, ps)
slab("gap", 2.67, 1.85, .03, .05, .005, DARK, ps, (0, 0, .21))
slab("top", 2.7, 1.88, .36, .05, .035, GREY, ps, (0, 0, .235))
lathe("ring", [(.86, .59), (.86, .598), (.835, .598), (.835, .585)], DARK, ps, (0, .06, 0))
lathe("disc", [(.83, .58), (.83, .612), (.80, .628), (.36, .634), (.355, .626), (.335, .626), (.33, .634), (.0001, .636)], GREY, ps, (0, .06, 0))
for x, y, r in ((-1.04, -.62, .17), (1.04, -.62, .17), (-1.04, -.27, .085)):
    lathe("rim", [(r + .02, .59), (r + .02, .5975), (r, .5975), (r, .585)], DARK, ps, (x, y, 0))
    lathe("key", [(r, .58), (r, .63), (r - .02, .645), (.0001, .645)], KEYS, ps, (x, y, 0))
slab("power", .05, .025, .004, .01, .001, mat("green", "3DDC84", .4, emit=3), ps, (-1.04, -.41, .594))
for s_ in (-1, 1):
    for i in range(7): slab("vent", .3, .022, .004, .01, .001, DARK, ps, (s_ * 1.1, .28 + i * .075, .5925))
SLOT = .5  # the two sides: a memory card slot over a controller port
for x in (-SLOT, SLOT):
    prism("plate", rrect(.8, .5, .03, 5, x, .3), -.955, -.93, .008, SHADE, ps, seg=3)
    prism("slot", rrect(.5, .1, .02, 5, x, .425), -.958, -.93, .001, DARK, ps, seg=1)
    prism("port", rrect(.62, .19, .06, 8, x, .19), -.958, -.93, .001, DARK, ps, seg=1)
    for i in range(9): prism("pin", circle(.012, 12, x - .2 + i * .05, .19), -.963, -.95, .002, SILVER, ps, seg=1)

# ---------- the memory card and the cable ----------
card = empty("card", ps)
CARD = mat("card", "3A3D46", .45, 0, .3)
slab("body", .42, .62, .075, .04, .012, CARD, card, (0, 0, -.0375))
slab("grip", .3, .1, .004, .02, .001, DARK, card, (0, -.2, .0375))
slab("glass", .2, .12, .004, .012, .001, GLASS, card, (0, -.04, .0375))
slab("lit", .14, .02, .001, .004, .0002, mat("oled", "8FD3FF", .4, emit=3), card, (-.01, -.03, .0418))
IN = (SLOT, -1.02, .425)
E = Vector((SLOT, -1.33, .425))                     # the card's USB-C, when it is in
cable = empty("cable", ps)
HOME = Vector((1.65, -1.6, .3))                     # where the Link stands, next to the console
P = [E + Vector((0, -.12, 0)), E + Vector((0, -.3, -.02)), E + Vector((.08, -.5, -.2)), E + Vector((.42, -.62, -.36)), HOME + Vector((-.34, -.2, -.27)), HOME + Vector((-.12, -.06, -.27)), HOME + Vector((-.07, 0, -.24)), HOME + Vector((-.07, 0, -.1))]
cord = tube("cord", spline(P), .021, CORD, cable)
cord.data.splines[0].use_smooth = True
plug = empty("plug", cable, E)
o = slab("plug", .11, .16, .065, .03, .014, CORD, plug, (0, -.1, -.0325))
o = slab("tip", .085, .06, .028, .012, .004, SILVER, plug, (0, 0, -.014))

tv, tvs, tvd = television()
ph, phs, phd = phone()
lamp, light_on = pendant()
tiles = [tile("trophy", YELLOW, SLATE), tile("wifi", CERAMIC, CRS), tile("save", mat("t_sqr", "E85BC0", .3, 0, .7), CERAMIC), tile("house", mat("t_tri", "1FB98A", .3, 0, .7), CERAMIC)]
for e_ in tiles:
    for o in e_.children_recursive: o.visible_glossy = False

# ---------- the film ----------
# f, to: first and last frame; hold: screen heights it lasts; zoom: how close on a phone
CHAPTERS = [dict(id="hero", f=30, hold=.15, zoom=0.68), dict(id="link", f=76, to=116, hold=1.9, zoom=0.68), dict(id="tv", f=150, to=184, hold=1.5, zoom=0.72),
            dict(id="web", f=212, to=244, hold=2.4, zoom=0.92), dict(id="home", f=272, to=290, hold=1.2, zoom=0.74, dark=True), dict(id="case", f=322, to=380, hold=2.6, zoom=0.92)]

for f, p, r, s in ((0, (0, .4, 0), (0, 0, 170), 1), (30, (0, 0, .06), (-10, 16, -24), 1), (46, (.2, 0, .1), (-10, 16, -40), .95), (72, (1.4, -1.5, -.66), (0, 0, -18), .36), (112, (1.4, -1.5, -.66), (0, 0, -14), .36),
                   (150, (1.4, -1.5, -.66), (0, 0, -10), .36), (186, (1.4, -1.5, -.66), (0, 0, -6), .36), (202, (2.4, -1.5, -4), (0, 0, 60), .36), (203, None, None, 1e-6),
                   (243, (-.5, 0, -4), (0, 0, 120), 1e-6), (244, (-.5, 0, -4), (0, 0, 120), .9), (266, (-.42, 0, -.12), (-6, 10, -20), .9), (290, (-.42, 0, -.08), (-6, 10, -10), .9),
                   (322, (0, 0, 0), (-4, 0, -38), .98), (342, (0, 0, 0), (-4, 0, -44), .98), (358, (0, 0, 0), (-6, 8, -20), 1), (380, (0, 0, .02), (-10, 16, 22), 1.04)): K(dev, f, p, r, s)

# the console comes in with the Link; the card goes in, the cable grows, the TV comes down
G = -.99
fly(ps, (42, (-.3, 2.5, -4.2), (0, 0, 60), 1), (68, (-.35, .1, G), (0, 0, 24), 1), (112, (-.35, .1, G), (0, 0, 14), 1), (150, (-.25, .1, G), (0, 0, 0), 1), (186, (-.25, .1, G), (0, 0, 0), 1), (202, (-.25, .1, -4.6), (0, 0, -20), 1), (203, None, None, 1e-6))
fly(card, (60, (SLOT, -2.3, 1.0), (30, 0, 50), 1), (78, (SLOT, -1.7, .62), (8, 0, 0), 1), (90, IN, (0, 0, 0), 1))
fly(plug, (88, E + Vector((.2, -.7, .1)), (0, 0, 20), 1), (97, E, (0, 0, 0), 1))
cable.hide_render = False
for f, v in ((94, 0), (112, 1)): cord.data.bevel_factor_end = v; cord.data.keyframe_insert("bevel_factor_end", frame=f)
K(cord, 94, s=1e-6); K(cord, 95, s=1)
fly(tv, (116, (0, 1.3, 7.6), (0, 0, 14), 1), (142, (-.25, 1.12, .6), (0, 0, 0), 1), (150, (-.25, 1.12, .6), (0, 0, 0), 1), (186, (-.25, 1.12, .6), (0, 0, 0), 1), (202, (-.25, 1.3, 7.6), (0, 0, -14), 1), (203, None, None, 1e-6))

# the phone, then the lamp
fly(ph, (182, (.4, 0, -4), (0, 10, 100), 1.12), (206, (0, 0, .02), (3, 0, 22), 1.12), (244, (0, 0, .02), (2, 0, -16), 1.12), (260, (-.6, 0, 4.2), (0, -10, -90), 1.12), (261, None, None, 1e-6))
LP = (1.05, -.75, .62)
fly(lamp, (242, (LP[0], LP[1], 4.2), (0, 14, 0), 1), (262, (LP[0], LP[1], LP[2] - .08), (0, -5, 0), 1), (270, LP, (0, 3, 0), 1), (276, LP, (0, 0, 0), 1), (292, LP, (0, 0, 0), 1), (308, (LP[0], LP[1], 4.2), (0, 8, 0), 1), (309, None, None, 1e-6))
for f, v in ((272, .02), (280, 1), (294, 1), (304, .02)): light_on(f, v)

HOVER = [((-1.36, -.7, .98), (6, -8, 26)), ((1.4, -.7, 1.04), (6, 9, -22)), ((-1.44, -.9, -.6), (8, 6, 20)), ((1.44, -.9, -.5), (6, -8, -22))]
for i, (e_, (hp, hr)) in enumerate(zip(tiles, HOVER)):
    out = [(34, hp, hr, 1), (48 + i * 2, tuple(a * 2.6 for a in hp), (30, 40 * (-1) ** i, hr[2] * 3), .9), (50 + i * 2, None, None, 1e-6)]
    fly(e_, (0, tuple(a * 2.3 for a in hp), (50, 40 * (-1) ** i, 100), 1), (22 + i * 2, hp, hr, 1), *out)
    if i == 0: fly(e_, (268, (.1, -.9, -.95), (0, 0, 120), 1e-6), (276, (.98, -.7, -.42), (4, -6, -20), .95), (290, (.98, -.7, -.38), (4, 4, -10), .95), (306, (2.6, -.7, -.4), (0, 0, 90), .9), (307, None, None, 1e-6))

# the case opens towards the camera (in the case's own axes: z = out of the lid) and closes again
def part(o, *steps):
    o0 = Vector((0, -34.55 * MM, -5.25 * MM))
    for f, v in steps: K(o, f, o0 + Vector(v))
part(lid, (302, (0, 0, 0)), (312, (0, -.45, .03)), (324, (0, -.3, 1.15)), (340, (0, -.3, 1.2)), (350, (0, -.45, .03)), (358, (0, 0, 0)))
part(board, (306, (0, 0, 0)), (326, (0, 0, .52)), (340, (0, 0, .55)), (350, (0, 0, 0)))

shots((0, 11, 1.2, 0), (30, 10.8, .5, 0), (72, 10, 3.0, -.55), (112, 9.4, 3.2, -.55), (150, 11.6, 1.9, .28), (186, 11, 1.7, .28), (212, 9.6, .5, 0), (244, 9.2, .3, 0), (272, 10, .5, 0), (290, 9.6, .4, 0), (322, 10.4, 1.2, 0), (342, 10, 1.2, 0), (380, 9.8, .6, 0))
for f, z in ((0, -1.3), (30, -1.3), (44, -1.3), (60, G), (186, G), (206, -14)): K(floor, f, (0, 0, z))
lights((0, DAY, .36), (246, DAY, .36), (266, DIM, .02), (294, DIM, .02), (316, DAY, .36))


def closing():
    for m in (TRI, CIR, CRS, SQR): bsdf(m).inputs["Emission Color"].default_value = bsdf(m).inputs["Base Color"].default_value; bsdf(m).inputs["Emission Strength"].default_value = 1.6


run(CHAPTERS, {"tv": (tvs, *tvd, 117, 202), "phone": (phs, *phd, 183, 260)}, tiles, closing)
